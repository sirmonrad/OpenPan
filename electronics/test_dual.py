"""Run an actual Pico event loop against deterministic peripherals."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest
from unittest.mock import patch, Mock


class Loop(unittest.TestCase):
    def test_mixed_roll(self):
        time = [0]
        frames = []
        leds = []
        def switch(number, *args, **kwargs):
            pin = Mock()
            if number == 25:
                pin.value.side_effect = lambda value: leds.append((time[0],value))
            elif number == 14:
                pin.value.side_effect = lambda: not any(
                    start <= time[0] < start+100 for start in (300,800,1500,3000))
            else:
                pin.value.side_effect = lambda: (number in (20,22)) == (time[0] < 1050)
            return pin

        def delay(ms):
            time[0] += ms
            if time[0] > 3700:
                raise StopIteration

        def read(*args):
            travel = 52.5 * min(1,max(0,(time[0]-1800)/1000))
            angle = round(travel*4096/33.5)%4096
            return bytes((32,angle>>8,angle&255))

        class FakePanel:
            def __init__(self):
                self.screen = Mock()
                self.screen.text.side_effect = lambda line,*args: frames.append(line)
                self.bus = Mock()
                self.buffer = bytearray(1025)

            def refresh(self):
                self.show(["EXPOSURE"])

        machine = Mock()
        machine.Pin.side_effect = switch
        machine.I2C.return_value.readfrom_mem.side_effect = read
        spec = spec_from_file_location("app", Path(__file__).with_name("dual.py"))
        app = module_from_spec(spec)
        with patch.dict("sys.modules", {"machine":machine,"panel":Mock(Panel=FakePanel)}), \
                patch("time.ticks_ms", lambda:time[0], create=True), \
                patch("time.ticks_diff", lambda a,b:a-b, create=True), \
                patch("time.sleep_ms", delay, create=True):
            spec.loader.exec_module(app)
            with self.assertRaises(StopIteration):
                app.run()
        self.assertIn("WIND 52.5 mm", frames)
        self.assertIn("65 FULL FRAME", frames)
        self.assertIn("36 INNER TABS", frames)
        self.assertTrue(any(value for _, value in leds))
        self.assertFalse(leds[-1][1])
        self.assertEqual(frames[-2:], ["EXPOSURE","36 INNER TABS"])
