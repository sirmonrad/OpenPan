# One-frame motor experiment

[Trial code](../electronics/drive.py) · [Driver datasheet](https://www.ti.com/lit/ds/symlink/drv8833.pdf)

The boot program only observes manual winding. The separate trial function defaults to disabled. Use a guarded bench fixture with sacrificial film. A motor, clutch, driver and mounting bracket are external to the panel and CAD.

## Select the drive

Measure peak film pull with a spring scale across the full roll, then measure slip or damage force on scrap. Required spool torque in mN·m = force in N × spool radius in mm. At an illustrative 0.5 N and 11.1 mm radius that is 5.55 mN·m before losses. Set an adjustable slipping clutch above normal draw and below the measured damage threshold. If no margin exists, fix the film path first.

A 60 rpm output at a 7–11.1 mm radius moves about 44–70 mm/s. Start with a low-current 6 V geared brushed motor in this speed class, measured at the chosen supply. Use a removable coupling to the take-up hex drive and disconnect it for manual rewind. Fit the encoder to the independent measuring dial. Test shaft alignment with the finder removed. Do not select the motor on nominal speed alone.

## Independent protection and wiring

Use a DRV8833 carrier with accessible nSLEEP and nFAULT and verified current limiting. Check its pull-ups and current-sense implementation. Choose trip current using the actual motor, carrier thermal limits and measured pull. Fit a fused, current-limited motor supply and a physical power cutout in series with a normally open hold-to-run contact and door switch that closes only with the door shut. Use separate isolated switch poles for GPIO sensing. Confirm releasing either physically cuts motor power even with software stalled. Use local bulk and bypass capacitors per the carrier documentation. Connect motor supply ground and Pico ground at the driver. Keep VM off the Pico.

| Signal | Wire |
|---|---|
| AIN1 | GP18 PWM with 10 kΩ pull-down |
| AIN2, BIN1, BIN2 | Ground |
| nSLEEP | GP19 with hardware pull-down. Verify it reads low at reset |
| nFAULT | GP17, open-drain pull-up to 3.3 V only |
| GP15 | Hold contact to GND while pressed |
| GP16 | Door contact to GND only when closed |
| AOUT1/2 | Geared motor, verify forward direction uncoupled |

## Qualification sequence

1. Check reset and release behaviour with a meter and motor disconnected. Validate the [encoder](../electronics/README.md) including direction and pitch. The trial uses the default Meter settings. Transfer your calibration to its constructor before coupling.
2. Run the trial only from a stopped MicroPython application in the REPL, with meter.py and drive.py installed. Use `import drive` then `drive.trial(enabled=True)` after independent protection is verified. Start with the hold switch released. Press within five seconds and keep holding for one cycle. The function issues no reverse command.
3. PWM starts at a provisional 35%, drops to 18% at 60 mm, then coasts from 66.5 mm. Driver fault, release, open door, lost encoder reference, overtravel, lack of 0.25 mm progress in 300 ms or total time above 8 s abort the run. The code samples coast for about 250 ms. Measure final position after complete rest. PWM percentages provide no guarantee of safe torque.
4. Test disconnected encoder, release and door opening on an unloaded fixture first. Verify current limiting with an appropriate test load. On scrap film measure ten pitches each at start, middle and end of roll. Every final pitch must be 66.5–67.5 mm without scratches, torn holes or systematic drift. Record coast and current before changing speed or cutoff. Stop if the clutch slips during normal advance.

There is no independent jam detector in the software beyond the encoder timeout. A blocked interpreter can leave PWM running. Keep the mechanical clutch, independent power cutout and electrical protection in place.
