# OpenPan 0.4 · exposure panel

[Full STEP assembly](installed.step) · [Tray](tray.stl) · [Cover](cover.stl) · [KiCad PCB](panel.kicad_pcb) · [Firmware](../electronics) · [Motor test plan](drive.md)

![Rear control panel with display opening and three orange keys](installed.png)

The three keys select ISO, aperture and exposure compensation from left to right as seen from the rear. The panel recommends a manual leaf-shutter setting. It does not fire the shutter. A separate flat incident sensor measures illumination at the subject. Keep the sensor clear of the photographer's shadow.

## Electrical layout

![Control board with J1 to J4 headers and three switch footprints](panel.png)

The 84 × 38 mm two-layer board carries the three switches and distributes I²C1. The Pico, AS5600, external sensor and optional motor driver are separate modules. Use a USB-powered original Pico. Retain the [film indicator wiring](../electronics/README.md) on I²C0. Connect or change wiring with power removed.

| Connector | Pin 1, square | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|
| J1 to Pico | GND | 3V3 OUT | GP6 SDA | GP7 SCL |
| J2 128 × 64 SSD1306, 0x3C | GND | 3V3 | SDA | SCL |
| J3 BH1750, ADDR low, 0x23 | GND | 3V3 | SDA | SCL |
| J4 to Pico | GND | GP10 ISO | GP11 aperture | GP12 EC |

**Check J2 carefully.** Many OLED modules swap SDA and SCL or reverse the power pins. Match by signal with short wires. The PCB uses header footprints for solder points. Tall connectors will not fit the housing. Verify both modules support 3.3 V operation including pull-ups. Use one effective pair of pull-ups to 3.3 V on this bus, initially 4.7 kΩ if none are fitted. Check rise time with the intended cable. Switches short each GPIO to ground using internal pull-ups. Never route motor current through J1.

| Qty | Bench parts | Check before ordering |
|---|---|---|
| 1 | Panel PCB, 1.6 mm FR4 | Print at 1:1 and verify footprint orientation |
| 3 | 6 × 6 mm through-hole momentary switches, 13 mm total height | 6.5 × 4.5 lead pitch, same-side pin continuity |
| 1 | SSD1306 I²C display | 27 × 26 × 4 mm envelope, centre the active area in the 27 × 16 window |
| 1 | BH1750FVI breakout with flat diffuser | Confirm ADDR low and calibrate with diffuser installed |
| 4 | M2.5 fastening sets | Trial 2.1 mm pilot tapping in scrap material before choosing screw length |
| 1 each | Tray, cover and low-profile wiring harness | Check strain relief, insulation and attachment to back |

## Mechanical checks

The rounded pod is 90 × 44 × 16 mm before switch protrusion. The tray sits flush against the removable back. Attach temporarily with an external fixture. Avoid penetrating the film chamber. The screw centres form a 76 × 30 mm rectangle. The 3 mm under-board space requires trimmed insulated leads. Route wires through the bottom relief and verify they do not get pinched between bosses. Mock up display supports and a cable restraint before use. CAD omits those, wires, solder joints, screws, mounting adhesive and external modules. Confirm all three stems move freely, the door can be removed and the photographer can reach both finder windows.

## Run and calibrate

Copy `meter.py`, `exposure.py`, `panel.py` and `main.py` from electronics to the Pico. The display initializes at boot. Hold each key until its value changes, then release. Settings reset to ISO 100, f/6.3 and zero compensation at power-up. Press and release GP14 while stationary to enter the winding display. During winding, the Pico defers OLED transfers and uses the LED and serial console. Press and release GP14 again to stop observing and return to exposure mode. An encoder fault disarms tracking. Ignore stale displays after a bus error and recheck position before resetting.

The [BH1750 datasheet](https://www.mouser.com/datasheet/2/348/bh1750fvi-e-186247.pdf) describes continuous high-resolution mode. At default measurement time, use lux = raw × GAIN / 1.2. With the [flat incident convention](https://en.wikipedia.org/wiki/Exposure_value) C = 250, exposure time in seconds is 250 × aperture² × 2^EC / (lux × ISO). At 20,000 lux, ISO 100 and f/8, expect 1/125 s. Positive EC increases exposure. The signed EV beside the selected speed is the exposure from rounding relative to the requested exposure. A positive residual means more light. Outside ±0.55 EV the nearest available speed is flagged. Zero and full-scale raw values are rejected.

Compare with a calibrated incident meter at three illumination levels under daylight and indoor light. Use the same position, orientation and receptor type. Set GAIN in panel.py to the median reference-lux / uncorrected-lux ratio. Repeat at new levels. Target ±0.5 EV before rounding. Reject systematic low-light or spectral errors even if one calibration point agrees. The sensor cannot measure reflected scene luminance or TTL exposure.

## Rebuild and verify

The editable electrical source is a Python-generated layout with named nets and the wiring table above. No standalone schematic or manufacturing release is included. KiCad DRC checks layout rules and connectivity against assigned nets. Independently verify the pin table against hardware.

```sh
# Debian KiCad 9 with pcbnew and standard footprints
/usr/bin/python3 controller/board.py
kicad-cli pcb drc controller/panel.kicad_pcb --exit-code-violations -o /tmp/openpan-drc.txt
kicad-cli pcb render controller/panel.kicad_pcb -o controller/panel.png --width 1500 --height 830 --zoom 1.22
# In the CAD environment from cad/README.md
python controller/housing.py
python cad/preview.py --panel
python -m unittest discover -s electronics
```
