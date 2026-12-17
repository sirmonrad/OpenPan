# Film travel indicator · bench circuit

The original Raspberry Pi Pico reads an AS5600 magnetic encoder over I²C. It integrates signed changes of shaft angle to measure film travel. The USB console shows millimetres and the onboard LED indicates the allowed stop window. Winding remains manual. This circuit has no shutter or motor outputs.

## Wiring with USB disconnected

Use a non-wireless Pico running MicroPython, a **3.3 V compatible AS5600 breakout** with accessible I²C, a matching diametrically magnetized two-pole magnet, a normally open pushbutton and short leads. Use USB as the only supply. Check the breakout schematic first. Use a common ground and pull both bus lines up to 3.3 V only.

| Pico physical pin | Signal | Connection |
|---|---|---|
| 36 | 3V3 OUT | Breakout 3.3 V input |
| 38 | GND | Breakout GND and one button terminal |
| 6 | GP4 / I2C0 SDA | SDA |
| 7 | GP5 / I2C0 SCL | SCL |
| 19 | GP14 | Other button terminal, internal pull-up |
| On board | GP25 | LED on original Pico |

Fit one 4.7 kΩ pull-up per I²C line to 3V3 if the module lacks them. Follow the breakout instructions for DIR and supply configuration. Do not apply 5 V to GPIO. The driver uses 7-bit address 0x36 and reads status and the 12-bit raw angle starting at 0x0B. It never writes permanent settings.

[Sensor datasheet](https://www.mouser.com/pdfdocs/AMS_AS5600_Datasheet_EN.PDF) · [Pico pinout and electrical specifications](https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf) · [MicroPython RP2 setup](https://docs.micropython.org/en/latest/rp2/quickref.html)

## Bring-up

1. Start off-camera. Centre the magnet on a test shaft with the stationary sensor facing its flat end. Adjust spacing using the sensor datasheet and magnet status. For camera trials mount the magnet on the **small measuring dial**. A separate clamp must hold the sensor. Remove the finder for access if necessary. Neither fixture nor electronics is in the STEP model.
2. Copy [meter.py](meter.py) and [main.py](main.py) to the Pico filesystem and reboot with the serial console open. Do not put film under tension during reset. Press and release the button at a known start mark. During a run the button exits tracking. Press again at a known start mark to re-arm. See the [optional exposure panel](../controller/README.md) and [separate motor trial](../controller/drive.md).
3. Rotate slowly in the advance direction. If counts go negative, reverse the direction setting in main.py. Verify two turns read 67 mm. This checks angle integration only. Calibrate actual mm per turn from [scrap film measurements](../cad/README.md#measure-film-travel), then replace the 33.5 pitch value.
4. Stop at 67 mm. The LED lights from 66.5 through 67.5 mm. Approach slowly because the console refreshes every 100 ms. Mark and check each physical gap. Re-zero only after recording the result.
5. Loss of signal, invalid magnet status, a sample gap over 40 ms, a jump over a quarter turn, reverse travel beyond 0.5 mm or overshoot disarms the display. Recover the physical reference before pressing the button again. Position is lost on reboot. Disconnect power before changing wiring.

Nominal resolution is 33.5/4096 ≈ 0.0082 mm per count. Effective accuracy depends on traction, magnet alignment and roller diameter. Keep bench speed below two turns per second. Fast movement can alias into plausible readings. No encoder can infer film slipping past this roller from shaft angle alone.

Run `python -m unittest discover -s electronics` on a host. The tests use simulated bus data. Hardware timing, magnetic interference and LED visibility still need bench measurements. Keep any future motor driver isolated from this experimental readout until independent end-of-roll and jam protection have been demonstrated.
