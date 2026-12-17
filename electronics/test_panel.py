"""Simulate display transfers and button latching on the host."""
import unittest
from unittest.mock import Mock, patch
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path


class Display(unittest.TestCase):
    def test_idle(self):
        machine = Mock()
        graphics = Mock()
        bus = machine.I2C.return_value
        bus.readfrom.return_value = bytes([0x5D, 0xC0])
        machine.Pin.return_value.value.return_value = 1
        spec = spec_from_file_location("panel", Path(__file__).with_name("panel.py"))
        module = module_from_spec(spec)
        with patch.dict("sys.modules", {"machine": machine, "framebuf": graphics}), \
                patch("time.sleep_ms", create=True):
            spec.loader.exec_module(module)
            panel = module.Panel()
            panel.refresh()
            self.assertEqual(len(bus.writeto.call_args.args[1]), 1025)
            self.assertIn("INCIDENT  ISO100", str(panel.screen.text.call_args_list))
            panel.keys[0] = Mock()
            panel.keys[0].value.return_value = 0
            panel.refresh()
            panel.refresh()
            self.assertEqual(panel.indices, [1,0,0])
            bus.readfrom.return_value = bytes([255,255])
            panel.refresh()
            self.assertIn("CHECK LIGHT", str(panel.screen.text.call_args_list))
