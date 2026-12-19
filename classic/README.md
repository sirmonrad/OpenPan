# OpenPan Classic 0.9 · bench pack

[Handheld mockups, finder comparison and print files](handling.md)

A fixed 65 × 24 mm back for 135 film. Keep the low rectangular silhouette, single finder, knurled wind control, manual rewind and removable rear door. The current CAD tests the film path. The handheld enclosure is still in development.

## 1 · Inspect the gate

[Gate STEP](out/gate.step) · [Inspection PDF](out/gate.pdf) · [Slip gauge STL](out/gauge.stl) · [Fit assembly STEP](out/fit_only.step)

G01 replaces both sheets on the [0.8 chassis](../manufacture/out/chassis.stl). Use the matching [back](../manufacture/out/back.stl) and the existing pressure plate. The fit assembly contains the old wheel and provisional lens adapter for interference checks only. Keep both out of fabrication orders. Do not mix in the older recessed M3 screws or stepped alignment plug.

Quote a 79 × 47 × 3 mm finished aluminium gate. The one-piece reliefs run through both ends at 0.60 mm depth. Confirm the full-width relief and smooth exits after finishing. Verify all four M2.5 × 8 heads clear the film throughout lateral play. The 64.9 × 23.9 mm gauge enters from the lens side with the board removed. Check its finished size and never force it. It checks gross obstruction only. Measure the actual aperture and clamped lands per the drawing.

Follow [loaded plane inspection](../build07/assembly.md#3--verify-the-loaded-plane-and-film-travel) at nine positions and three roll fills. Require absolute error plus uncertainty ≤0.05 mm everywhere. Reject snags or marks across 30 advances each way. Retain the original two-sheet comparison as an independent experiment.

## 2 · Compare strip contact on the bench

[Shared stand](out/stand.stl) · [Sprocket](out/sprocket.stl) · [Roller](out/roller.stl) · [Sprocket STEP](out/sprocket_trial.step) · [Roller STEP](out/roller_trial.step)

Use scrap film only. Clamp the broad flat back to the bench. Slide a smooth Ø3 × 55 mm pin through the two cheeks and one rotor. Verify free rotation, centre the 36 mm rotor with loose spacers in the 41 mm opening and retain the pin externally. Face the film base toward the rotor. Keep the strip centred over the two edge rings. Use light hand tension and stop immediately on binding. Inspect the opposite side under raking light. The pin and printed bores are nominal. Check the fit coupon and finish journals before use.

Mark the wheel and stand. Compare 14 tooth intervals (1¾ turns, nominal 66.50 mm) with two roller turns (67 mm). The sprocket pitch radius assumes film follows a circular arc. Inspect tooth entry, release, actual travel and base scuffing before increasing wrap. The roller contacts 16–17 mm from centre. Check edge tracking. These are loose contact fixtures. They do not model take-up tension, an automatic stop, preload or rewind. Do not substitute them into the 0.8 body.

For the next integrated trial add a slipping take-up clutch, rewind release and mechanical stop. Test the roller with a sprung follower at 0.5–1.5 N. Copy [transport.csv](transport.csv) per mechanism. Record roller or sprocket, three stock names, low/mid/high fill, indices 1–10 per group, measured pitch and clean=yes only for damage-free travel. Keep scans and test three complete rewinds separately. Require all 90 pitches within 66.5–67.5 mm and sample SD ≤0.15 mm per group and overall. The sprocket sits on the lower limit. Prefer it only if it passes, otherwise qualify the roller or revise both.

## 3 · Lens decision

| Candidate | Use | Evidence still needed |
|---|---|---|
| Sony FE 24–50 mm f/2.8 G (assumed variant) | Digital composition preview | A 36 × 24 mm design does not guarantee a 69.29 mm image circle. Direct use also needs electronic focus, aperture control and a shutter. |
| Mamiya Press 50 mm f/6.3 | First light with matched receiver, leaf shutter and helicoid | Actual seating distance, sweep, mass, corner illumination and retention |
| Schneider 47 mm Super-Angulon XL in leaf shutter | Compact candidate | Verify exact model, shutter, helicoid, rear clearance and assembled size before selection |

On a full-frame Sony body use 25, 26 or 28 mm to preview 45, 47 or 50 mm respectively. Crop centrally to 65:24 at full width. This matches approximate framing only.

Use the [screen fixture](../build07/fixtures/screen.step) and [donor procedure](../build07/review.md). Copy [donor.csv](donor.csv) per sample. Each row represents a fresh infinity remount from the same labelled seat to emulsion. Enter combined uncertainty and minimum clearance through focus and shutter operation. Record photos, stack, lock and rear sweep separately, linked by sample ID to [optical results](../docs/measurements.csv). Test at infinity, 2 m and near focus, wide open and at f/8.

**Hold B01/B02 machining** until the three registers agree within 0.03 mm, measured clearances exceed uncertainty, and the keyed metal load path and shim stack have been reviewed. The 60.1 mm placeholder cannot qualify a mount. Keep the lens independently supported until [retention testing](https://github.com/sirmonrad/OpenPan/issues/8) passes.

## 4 · First light and release

Before exposing fresh film, check shaft seals, removable back labyrinth, matte cavity and baffle clearance. Compare processed capped seam tests and a one-hour sunlight test against a dark control. Repeat after any seal change. Follow the [first roll sequence](../build07/assembly.md#5--first-exposures) using the measured advance. Preserve uncut borders, corner detail, gaps, blank frames and a bright-source flare test. Record failures. Calibrate a dedicated 95% linear finder at the three focus distances only after choosing the lens. See the [roadmap](../ROADMAP.md) for handheld release criteria.

## Reproduce from repository root

Use Python 3.12 and the [project environment](../CONTRIBUTING.md). The first command runs all suites and regenerates geometry in temporary storage. The next three write local outputs. The two CSV checks intentionally fail on blank templates.

```sh
python scripts/check.py
python classic/build.py
python classic/drawing.py
python classic/fixture.py
python classic/qualify.py
python classic/qualify.py donor classic/donor.csv
python classic/qualify.py transport classic/transport.csv
```

All CAD and calculated values are nominal. No physical tests, quotes or purchase commitments are represented here.
