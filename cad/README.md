# OpenPan 0.1 · mechanical fit study

[Download the STEP assembly](out/OpenPan.step) · [Inspect individual STLs](out) · [Edit the model](model.py)

![Exploded rear view showing the board, open chassis, guide rollers, gate, pressure plate, pads and rear cover](assembly.png)

From left to right, the turquoise lens board sits in front of the blue chassis. The orange gate screws onto four pillars inside it. The green plate presses the film against the gate using four compliant pads on the grey back. The orange knob drives the slotted take-up spool. The view looks from behind the camera toward the subject. Positive X projects left in this view.

**Use for dry fit and layout experiments only.** Start with scrap film and a removable dummy cassette. Light sealing, focusing and transport accuracy remain open. No production tolerances have been assigned.

## Rebuild

Tested with Python 3.12. Run in an isolated environment from the repository root.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r cad/requirements.txt
python cad/model.py
python -m unittest discover -s cad
python cad/preview.py
```

Change the defaults in `Design` and regenerate. Dimensions use mm. The origin is at the centre of the emulsion, Y runs up and Z points toward the scene. The film base extends toward negative Z. The STEP assembly preserves part names and positions. The STLs also use assembly coordinates. Reorient and place each on the build surface before slicing. Use the specified diameters for stock pins in preference to printed pins.

## Interface drawing in coordinates

| Feature | Nominal geometry |
|---|---|
| Chassis | 168 × 62 × 34, from z = −5 to +29 |
| Assembled envelope | 168 × 69.5 × 41 including knob, board and back, excluding hardware and lens |
| Gate | 79 × 47 × 3, rear at z = 0, centred 65 × 24 opening |
| Gate mounting | x = ±36, y = ±20, Ø3.3 clearance, Ø5.7 × 1.5 head recess |
| Board | 82 × 58 × 4, Ø54 exploratory bore, x = ±37 and y = ±24 hole centres |
| Back | 168 × 62 × 3, x = ±81 and y = ±22 hole centres |
| Plate | 76 × 33 × 1.5, contact at z = −0.14, installed pad thickness 3.36 |
| Guides | Ø7 on Ø2 × 62 pins, x = ±45, z = 3.5 |
| Take-up | x = +63, z = 13, Ø14 core, Ø25 flanges, 36 clear between flanges |
| Cassette reference | x = −63, z = 13, Ø25 × 49 cylindrical allowance only |

Body pilots are Ø2.5 for trial M3 tapping in suitable material. Threads, screw heads and inserts are absent from CAD. Check actual head diameter and height before cutting. Use low-profile gate hardware completely below the film surface. The board has only 3 mm of front web at the holes. Verify engagement and add inserts or bosses if needed. The 54 mm bore and z = 33 outer face do **not** establish a lens mount or optical registration.

## Dry assembly sequence

1. Measure the actual cassette including lip and end projections. Mark the exit tangent on the feed side. Try a temporary removable cradle. The cylindrical allowance alone cannot locate or restrain a cassette.
2. Fit both guide sleeves through the open rear, then insert the pins through the top. Temporarily retain the pins. Verify free rotation and deburr every edge near film.
3. Insert the spool and slide the 6 mm across-flats hex drive down from the top. Fit the knob with a removable retainer. The shaft runs in Ø7.4 clearance holes for this trial. Measure runout before adding round journals and axial retention.
4. Seat the gate on its pillars. Check both long rails with a straightedge. Feed scrap film emulsion toward the gate, across the rear tangents of the guides, then into the spool slot. The open rear provides access for threading.
5. Temporarily bond four compliant pads to the rear cover and the plate to the pads. CAD shows installed thickness. Select the free thickness by measuring drag and flatness. A rigid printed pad cannot supply preload.
6. Close the back without a lens. Observe motion through the front, then reopen to inspect the film. Mark the strip manually. Advance by measured length because knob angle per frame changes with roll radius. Remove film in room light only for sacrificial trials.
7. Record measured dimensions, material, process and deviations. Follow the [bench protocol](../docs/bench.md) before introducing fresh film.

## What the tests establish

The generator rejects invalid or disconnected parts, positive-volume pairwise overlaps above 0.00001 mm³, blocked straight film and gate volumes, and interference with the cassette cylinder. It reads back the exported STEP and checks solid count and validity. Contact faces are allowed.

Tests bound the rotating take-up assembly with enlarged cylinders, check a 36 mm aperture variant, and verify a deliberately misplaced spool fails. At 1,650 mm length and 0.14 mm stock, ideal tight winding gives an outer radius of about 11.1 mm. Air gaps, leader folds and eccentricity can consume the remaining flange margin.

The next revision needs a measured cassette cradle, pin and shaft retention, metered advance, rewind or dark unloading, seals around the door and shafts, a registered lens adapter and clearance checks for the actual ray cone. The 36 mm variant requires a separate gate. Mid-roll switching remains a later goal.
