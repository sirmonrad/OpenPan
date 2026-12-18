"""Independent host tests that probe OpenPan 0.8 firmware failure behaviour.

Each test PASSES when the reviewer's claimed failure behaviour is reproduced.
They import electronics/ from this repository and encode the behaviour of
commit 2a97487, so they are expected to FAIL once issue #11 is fixed.  They are
not part of scripts/check.py.  Run from the repository root:
    python -m unittest review/2a97487/analysis/fw_failures.py -v
"""
import sys
import unittest
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from unittest.mock import Mock, patch

EL = Path(__file__).resolve().parents[3] / "electronics"
sys.path.insert(0, str(EL))
from formats import Roll, pitch          # noqa: E402
from exposure import recommend           # noqa: E402


def ready_roll():
    r = Roll()
    r.update(65, 0.0, confirm=True)       # FIRST -> READY (lock 65 at 0 mm)
    return r


class StateMachine(unittest.TestCase):
    def test_overshoot_is_unrecoverable(self):
        r = ready_roll()
        r.update(65, 0.0, confirm=True)   # exposure asserted -> SELECT
        r.update(65, 0.0, confirm=True)   # lock next 65 -> WIND 67 mm
        self.assertEqual(r.state, "WIND")
        with self.assertRaises(ValueError):
            r.update(65, 67.6)            # 0.6 mm past target by hand
        self.assertEqual(r.state, "FAULT")
        # Winding back to the window does not clear it; no reset API exists.
        with self.assertRaises(ValueError):
            r.update(65, 67.0, confirm=True)
        self.assertFalse(hasattr(r, "recover") or hasattr(r, "reset"))

    def test_mask_bump_while_ready_faults(self):
        r = ready_roll()
        with self.assertRaises(ValueError):
            r.update(None, 0.0)           # lever knocked between detents
        self.assertEqual(r.reason, "MASK MOVED")

    def test_film_relaxation_after_stop_faults(self):
        r = ready_roll()
        r.update(65, 0.0, confirm=True)
        r.update(65, 0.0, confirm=True)
        r.update(65, 67.0, confirm=True)  # stop in window -> READY at 67.0
        with self.assertRaises(ValueError):
            r.update(65, 66.82)           # 0.18 mm spring-back of film/knob
        self.assertEqual(r.reason, "FILM MOVED")

    def test_exposure_count_is_user_asserted(self):
        r = ready_roll()
        r.update(65, 0.0, confirm=True)   # user presses "taken" without firing
        self.assertEqual(r.frames, 1)     # counted although no shutter event exists

    def test_mixed_pitches(self):
        self.assertEqual(pitch(65, 65), 67)
        self.assertEqual(pitch(36, 36), 38)
        self.assertEqual(pitch(36, 65), 52.5)
        self.assertEqual(pitch(65, 36), 52.5)


class Metering(unittest.TestCase):
    def test_bright_sun_is_out_of_range(self):
        with self.assertRaises(ValueError):
            recommend(65535, 100, 16)     # sensor saturated (~54.6 klx)
        lux, _, _ = recommend(65534, 100, 16)
        self.assertLess(lux, 55000)       # direct sun is ~100 klx


class Loop(unittest.TestCase):
    def test_single_slow_loop_stops_the_application(self):
        """One 45 ms loop gap while stationary (e.g. a GC pause) ends dual.run()."""
        time = [0]

        def pin(number, *a, **k):
            p = Mock()
            if number == 14:
                p.value.side_effect = lambda: True
            elif number == 25:
                p.value.side_effect = lambda v=None: None
            else:
                p.value.side_effect = lambda: number not in (21, 26)  # 36 mask closed
            return p

        def delay(ms):
            time[0] += 45 if time[0] == 200 else ms
            if time[0] > 600:
                raise StopIteration

        class FakePanel:
            def __init__(self):
                self.screen = Mock(); self.bus = Mock(); self.buffer = bytearray(1025)

            def refresh(self):
                self.show(["EXPOSURE"])

        machine = Mock()
        machine.Pin.side_effect = pin
        machine.I2C.return_value.readfrom_mem.side_effect = lambda *a: bytes((32, 0, 0))
        spec = spec_from_file_location("app", EL / "dual.py")
        app = module_from_spec(spec)
        with patch.dict("sys.modules", {"machine": machine, "panel": Mock(Panel=FakePanel)}), \
                patch("time.ticks_ms", lambda: time[0], create=True), \
                patch("time.ticks_diff", lambda a, b: a - b, create=True), \
                patch("time.sleep_ms", delay, create=True):
            spec.loader.exec_module(app)
            with self.assertRaises(ValueError) as ctx:
                app.run()
        self.assertIn("LOST REFERENCE", str(ctx.exception))

    def test_dual_ignores_meter_calibration(self):
        src = (EL / "dual.py").read_text()
        self.assertIn("counts*33.5/4096", src)   # calibrated pitch must be hand-edited
        self.assertNotIn("Meter(", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
