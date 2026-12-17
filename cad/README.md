# OpenPan 0.2 · manual transport study

[Download the STEP assembly](out/OpenPan.step) · [Inspect individual STLs](out) · [Edit the model](model.py)

![Exploded rear view showing the board, open chassis, guide rollers, gate, pressure plate, pads and rear cover](assembly.png)

From left to right, the turquoise adapter blank and lens board sit in front of the blue chassis. The orange gate screws onto four pillars inside it. The green plate presses the film against the gate using four compliant pads on the grey back. The small orange dial measures travel between the rewind and winding knobs. The thin orange frame represents a compressed gasket. The view looks from behind the camera toward the subject. Positive X projects left in this view.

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
| Guides | Feed Ø7 on Ø2 × 60 pin at (x,z) = (−45,3.5). Meter Ø10.663 nominal on Ø3 × 64 shaft at (+45,5.332) |
| Take-up | x = +63, z = 13, Ø14 core, Ø25 flanges, 36 clear between flanges |
| Cassette reference | x = −63, z = 13, Ø25 × 49 with assumed Ø7 socket relief at top |

Body pilots are Ø2.5 for trial M3 tapping in suitable material. Threads, screw heads and inserts are absent from CAD. Check actual head diameter and height before cutting. Use low-profile gate hardware completely below the film surface. The board has only 3 mm of front web at the holes. Verify engagement and add inserts or bosses if needed. The 54 mm bore and z = 33 outer face do **not** establish a lens mount or optical registration.

## Assembly and loading

The [0.1 study](https://github.com/sirmonrad/OpenPan/tree/6f8bb08/cad) preserves the original straight-through shaft design. Version 0.2 uses blind lower holes. Shafts rest at y = −29 mm in the nominal assembly. Check end friction and axial play before bonding any controls.

1. Clean all film-contact surfaces. Mount the gate with recessed heads. Fit the free feed sleeve and its pin from above. Seal the stationary pin head with removable opaque tape.
2. Fit the metering roller and take-up spool through the rear. Insert their shafts from above. Bond the measuring sleeve to its shaft and the small index dial to that shaft with the marks aligned. Keep adhesive out of bearings. Fit the hex drive and removable knob. Install the three felt washers under the controls before fixing knobs. Allow controls to rotate independently.
3. Insert the idler between the two rear-cover supports. Secure the Ø1.5 × 43 pin at its ends only. Check free rotation. Use compliant tread on the opposed contact bands. CAD specifies the loaded profile with zero geometric preload. Determine free diameter and compression by drag testing. Rigid printed rollers alone may slip.
4. Fit the compliant plate pads and cassette pads with removable adhesive. Cut the perimeter seal from opaque closed-cell sheet. The model shows 0.6 mm installed in the back recess. Trial 0.8 mm stock for 25% compression. Check even contact with transfer paper. Use soft felt for the 0.5 mm installed shaft washers. The gasket, felt and pads are sizing templates.
5. Lift the rewind control before loading the dummy cartridge. Seat it against the two partial saddles with the lip facing the feed guide. Lower the fork gently and turn to engage the cartridge bridge. The fork assumes a 2.4 mm slot and Ø6 outside diameter. Check actual cassette lip, end caps, socket, bridge and angular retention before applying torque. No positive axial latch is included.
6. Thread scrap leader across the rear guide tangents with emulsion facing the gate. Insert through the take-up slot without folding or taping it. Wind until captured. Close the back gently and ensure the idler straddles the stock without creasing the edges.
7. For rewind, release the winding knob to freewheel and turn the fork in the direction that draws film back into the cassette. Watch both the dial and take-up knob. Stop on rising resistance. Check leader release with scrap film before relying on rewind. Open in darkness if any exposed film may remain outside.

## Measure film travel

The film turns the small dial. The large knob pulls film. Mark the dial notch and the fixed chassis line in contrasting paint. Count **two full dial rotations** from the same reference for each panorama. No ratchet or automatic stop is fitted. The fixed 65 mm gate remains installed for this test.

- With no slip, travel = 2π × effective diameter. A 67 mm pitch needs Ø10.6634 mm. The target 1.5–2.5 mm gap allows only ±0.0796 mm diameter error if every other error is zero. A 1° total reading error contributes about 0.093 mm.
- Mark ten successive two-turn advances on scrap film. Measure individual spacings and total travel in mm. Repeat at low and high roll fill. Require **every** pitch to lie between 66.5 and 67.5 mm. Inspect for scratches, creep and reverse drag.
- Run `python cad/calibrate.py 665 20` for a synthetic example of 665 mm over 20 turns. The result is a 1.5 mm mean gap. A positive angle means extra rotation per frame. Resolve variable slip before changing roller diameter. Recheck band alignment at y = ±12.8 mm with real perforations and axial play.

## Fit a Mamiya Press donor mount

The annular blank is Ø64 outside, Ø54 inside and 20.6 mm long. Its base contacts the board at z = 33. Its top is at 53.6. A provisional 0.5 mm shim and 6 mm donor face stack would put the seating face at 60.1 mm. The [mount listing](https://35mm.org/mounts/mamiya-press) supplies this starting register. [Owner measurements](https://www.photo.net/forums/topic/161903-anybody-with-a-mamiya-press-that-can-give-me-a-measurement/) illustrate why the reference face matters. Consult the [Mamiya lens manual](https://www.cameramanuals.org/mamiya_pdf/mamiya_universal_lenses.pdf) for lens operation.

1. Obtain the actual receiver and serviced lens. Measure from receiver underside to the lens seating datum. Enter this as `donor_stack` in mm. Measure rear barrel sweep, release access, locking clearance and the required bore. Reject the blank if the wall or usable board area cannot carry the receiver.
2. Measure infinity registration on ground glass using the [bench protocol](../docs/bench.md). Set `register` to that measured value. The generator subtracts the board face, donor stack and planned shim thickness. Increasing the shim on a fixed blank moves the lens farther from film.
3. Use a supported bench fixture for the trial. Transfer the actual fixing pattern only after verifying the seating face and full ray path. No bayonet lugs, donor holes or load-bearing fastener design are supplied. Keep the lens independently supported.

## Verification limits

The generator checks one valid solid per part, pairwise overlap above 0.00001 mm³, the central gate passage, flat film span and a simplified cassette with socket relief. It reopens STEP and checks validity and solid count. Tests cover rotational envelopes, a deliberately colliding spool, alternate gate and stock, adapter stack and metering arithmetic.

Static clearance cannot establish traction, felt drag, cassette interchangeability, film flatness, optical coverage or light tightness. Inspect the board seam and threaded holes as well as shaft penetrations. Run the capped seam exposure and control test in the [bench plan](../docs/bench.md) before photographing. Mid-roll switching, powered transport and coupled focusing remain future work.
