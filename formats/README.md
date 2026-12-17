# OpenPan 0.5 · mid-roll format bench

[36 mm assembly](out/standard.step) · [65 mm assembly](out/panorama.step) · [Changed parts](out) · [Pico application](../electronics/dual.py) · [Shadow estimates](shadow.csv)

![From the lens side, two orange wings close over the sides of the gate or park parallel to the lens axis](positions.png)

The **left** view shows the standard setting. Both levers point inward. The **right** view shows panorama. Both levers point toward the subject. Orange blades pivot into the space behind the lens, leaving the transport chambers free. The cutaway hides the chassis, bearings, stops and seals.

This is a manual bench mechanism. It retains the full 65 × 24 mm gate, stationary film rails and original 50 mm finder. Four external endpoint contacts tell the Pico which frame to indicate and how far to wind. The shutter is independent. A warning cannot prevent an exposure.

## Hardware changes

Start with the [existing back](../cad/README.md) and [panel](../controller/README.md). Replace the chassis with the 0.5 version before assembly. Do not drill the earlier camera with the film path assembled.

| Qty | Item | Dimensions or role |
|---|---|---|
| 1 | Modified chassis | Two Ø1.9 mm journals at x = ±33.4, z = 5.1, through the bottom and blind at y = 29.5. Four integral stop posts on the bottom. |
| 2 | Shaft | Ø1.6 × 62.5 mm straight stock. Check concentricity and axial retention. |
| 2 | Blade and sleeve | Opaque 0.25 mm sheet, height 28 mm. Sleeve Ø2.7 outside, Ø1.7 inside, 32.6 long. Use thin blackened stock for optical trials. |
| 2 | Lever | 12 mm arm with Ø1.7 bore and Ø5 hub |
| 2 | Shaft seal | Black felt, Ø6 outside, Ø2.2 inside, 0.5 installed thickness |
| 4 | End contacts | Normally open, low actuation force. External adjustable brackets, wiring and retention springs are still required. |

The STEP files include both sleeves as part of the blade solids. Meshes express the nominal geometry. A printed 0.25 mm web may curl or transmit light. Keep all edges deburred and matte. Fit blades through the open back before installing the gate. Insert shafts from below through the seals, levers and sleeves in the appropriate stacked order, with seals between levers and chassis. Locate each leaf centrally between the pillars and bond its sleeve to the shaft without fouling the bearings. Set the lever against its inward stop with the leaf parallel to film. Secure the hub to the shaft. Check axial play, add a temporary clamp or detent and verify both positions remain stable without finger pressure.

The 0.15 mm nominal radial journal clearance is substantial for an optical mechanism. Measure repeatability and fit bushings if required. Check for light through each shaft bore. Confirm the parked blades clear the actual rear lens barrel at every focus position before mounting a lens. The CAD includes the adapter blank only.

## Optical limit to test first

**Use scrap film until the actual edge envelope is measured.** The blades are ahead of the emulsion. Cutting a 36 mm physical opening there would expose a wider negative. For a centred exit pupil at distance D from film and blade rear surface at z = 4.975 mm, the tip coordinate is 18 × (1 − z/D). At the trial D = 50 mm this gives ±16.209 mm. The assumed pupil distance is independent of the lens focal length.

With an 8 mm exit pupil diameter and D = 50 mm, the [geometric model](edges.py) predicts a 36 mm midpoint width and a 0.884 mm light transition at each edge. At D = 40 mm the same blades could expose 38.159 mm including both partial edges. Two standard frames on a 38 mm pitch could **overlap**. These are sensitivity examples, not measured properties of the Mamiya lens.

Measure the exit pupil from the image side and repeat at the intended focus and aperture extremes. Update PUPIL in edges.py and rebuild. Expose a uniform field and scan uncut film to measure actual light spread on each side. For symmetric frames require minimum measured travel minus half the sum of the two outer widths to leave at least 1 mm dark. For asymmetric frames subtract the actual adjacent half-widths. Reject a failing lens or mask setup before using the nominal firmware. Move the blades closer to film in a revised gate if edge softness is excessive.

For a calibrated strip, set OUTER in electronics/formats.py before copying to the Pico. For each mode use the larger of its nominal width and twice the maximum measured one-sided extent from the centre, rounded up. This accommodates asymmetric blur. For example, OUTER = {36: 38.2, 65: 65} gives 40.2 mm for consecutive standard frames and 53.6 mm for mixed frames. The default table retains nominal pitches for bench comparison. Wider spacing reduces yield and cannot sharpen an edge. Verify actual gaps again after adjustment.

## Wiring and finder cues

Keep the existing GP14 button, AS5600, display and incident sensor. Wire each contact from its GPIO to ground. Internal pull-ups are enabled. The two levers are the format controls. Do not use the switches as mechanical stops.

| Side | Standard contact | Panorama contact |
|---|---|---|
| Feed, x negative | GP20, pin 26 | GP21, pin 27 |
| Take-up, x positive | GP22, pin 29 | GP26, pin 31 |

Only matching endpoints on both sides are accepted. Test all contacts with a continuity meter. Inspect the blades directly because a loose sleeve can defeat lever sensing. The OLED reads **36 INNER TABS** for the [existing finder’s](../finder/README.md) 32.4 mm inner marks or **65 FULL FRAME** for its 58.5 mm outer frame. The marks are fixed. Confirm the actual field on ground glass and allow for parallax.

## One roll on the bench

Use the original Pico and the panel configuration. Copy meter.py, panel.py, exposure.py and formats.py from electronics. Install dual.py as main.py **instead of** the single-format application. Keep the motor disconnected. The separate drive.py trial assumes 67 mm throughout. Set signed travel per dial turn in dual.py from a measured strip. Position dummy film at a known fresh centre before boot, with enough leader for the widest first frame.

1. **FIRST** — set both levers and wait for the display to settle. Tap GP14 to lock the first width without winding.
2. **Exposure screen** — verify the finder cue, set exposure and take the photograph manually. Only then tap GP14 once to log it. The software cannot detect shutter release.
3. **SELECT** — move both levers as desired with the shutter closed. Check the preview distance. Hold the setting for at least 100 ms and tap GP14 to commit. Do not move film before WIND appears.
4. **WIND** — rotate slowly toward zero remaining travel. Stop at the onboard LED, which responds faster than the OLED. Aim for the centre of the ±0.5 mm window. Once stationary tap GP14 to confirm. An early tap is ignored. Wait for the exposure screen and repeat from step 2.

| Last exposure | Next exposure | Nominal travel |
|---|---|---|
| 36 | 36 | 38 mm |
| 36 | 65 | 52.5 mm |
| 65 | 36 | 52.5 mm |
| 65 | 65 | 67 mm |

Travel equals half the sum of widths plus 2 mm. The Pico accumulates signed encoder counts across wraps. The application rejects inconsistent masks when locked, uncommanded movement over 0.15 mm while stationary, overtravel, invalid magnetic status and lost sampling reference. A fault stops the application. Stop winding and inspect the physical reference. Do not reboot and treat partially advanced film as fresh. State is volatile. Recover in darkness or unload if uncertain. No end-of-roll detection is included.

## Rebuild and acceptance

Use the [CAD environment](../cad/README.md#rebuild) with DejaVu Sans available for the illustration.

```sh
python formats/edges.py
python formats/masks.py
python cad/preview.py --masks
python -m unittest discover -s electronics
python -m unittest discover -s formats
```

The CAD generator checks moving parts every 5° between stops, validates the modified chassis and reads both STEP files back. These are discrete checks. The host tests exercise all 16 switch combinations, every eight-frame sequence, faults and a simulated Pico transition. No physical roll has been tested.

Run 36 → 36 → 65 → 65 → 36 repeatedly on scrap at low and high roll fill. Record at least ten instances of each transition in [the log](trials.csv). Require no scratches, stable endpoints, travel within ±0.5 mm and the optical dark-gap test above. Verify loss of a contact during winding produces a fault. Repeat the capped light-leak test around both shafts.
