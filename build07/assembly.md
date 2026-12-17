# First roll · build sequence and stop conditions

Use the [BOM identifiers](bom.csv), [dimensioned sheets](drawings.pdf) and [0.6 assembly](../compact/out/panorama.step). X runs along film travel, Y up, Z toward the lens. The emulsion is at Z = 0. Keep one dated log per build with stock, process, gauge resolution and revisions.

## 1 · Commit only to the bench

1. Obtain processed scrap 135 film, a cassette and a matched lens and receiver for inspection. Complete the [donor checks](review.md) before machining B01 or B02. Keep the donor intact where possible.
2. Print the coupon. With the notch at upper left, the eleven nominal diameters from left to right are 1.5, 1.6, 1.7, 1.9, 2.0, 2.1, 2.3, 2.5, 2.7, 3.0 and 3.4 mm. Log the largest pin that enters without force. Ream a trial journal and inspect for binding. Verify thread engagement on a separate sample of the same wall thickness.
3. Quote the rail plate, pressure plate and rollers separately. Inspect the aperture, relief bands and recessed screws to sheet 1. The conditional limits in these sheets are proposed first-article criteria. Reject rough or proud surfaces before threading film.

## 2 · Build the manual transport

1. Clean A01 and check that all passages are open. Fit the grip using two A21 screws from the empty cartridge chamber. The heads must stay below its surface. Fit A17 feet and check the back remains removable. Cover every unused penetration, including both mask shaft bores, with opaque removable seals. Omit blades entirely for the first panorama series. If already installed, lock them fully forward and verify clearance.
2. Seat A11 on A08 from above. Install the measuring wheel A12 on A09, with the two narrow contact bands centred at Y = ±12.8. The free sleeve must rotate independently. Secure the measuring wheel and index to their shaft, without adhesive in bearings. Fit the felt rings under controls. See [the transport details](../cad/README.md).
3. Insert the take-up spool with its flanges outside the 35 mm film. Slide the hex shaft from above. Secure the knob after checking end friction. Engage the rewind fork gently in the dummy cassette. Verify the cartridge throat sits on the feed tangent and the shell cannot turn. Add temporary axial stops if needed. No shaft retention hardware is modeled.
4. Seat A03 on the four posts with the recessed face toward the back. Fit A19 screws and check each head with a straightedge. Keep both long rails clean. Assemble the rear idler between the A02 cheeks on A10. Fit A05, four A06 pads and A04 with the polished face toward the gate. Fit the A07 cassette pads. Use the actual 0.6 back, without the 0.4 tray.
5. Check drag by hand before fully closing. Route the strip emulsion toward the gate across the guide tangents and engage the spool slot without tape. Tighten the four A20 screws diagonally. Reject creasing at the idler, scratches visible under raking light, pinched perforations, erratic drag or rubbing screw heads. Rewind and verify clean leader release.

## 3 · Verify the loaded plane and film travel

1. Remove the entire lens board. With the back loaded with scrap, attach the probe plate in its place using suitable temporary fasteners. The plate is 5 mm thick, 1 mm thicker than B01. Check engagement and bottoming. The nominal front surface is at Z = 34.
2. Establish the rail plane with an independent calibrated gauge before loading. Transfer that reference to a stable stand or gauge block. At each of the nine sheet 3 positions use a non-contact sensor or a low-force stylus with a shank no larger than 4 mm over at least 34 mm reach. A probe that deflects the strip invalidates the reading. Never measure live film this way.
3. Record local front datum minus inward probe depth. Example: 34.02 minus 34.05 gives Z = −0.03 mm. Test start, middle and end of roll. Require absolute error plus measurement uncertainty no greater than 0.05 mm at every point. If it fails, adjust pad preload, rail finish or door flatness, then repeat. Remove the probe before winding.
4. With the camera open to the front, mark successive gate edges on scrap. Count two **measuring dial** turns per panorama. Measure ten consecutive pitches at each fill level, using extra scrap as needed. Require 66.5–67.5 mm each, no overlap and no scratches. Use [the calibration tool](../cad/calibrate.py) to diagnose repeatable errors. Check for slip first. Rewind three times without tearing film.

## 4 · Transfer focus and secure the receiver

1. Remove film and the complete rear door. Fit the C02 screen with the ground face toward the lens. Secure its edges with thin removable tabs outside the clear area. Use compliant strips on the carrier ledge. For 2.00 mm glass start at 1.00 mm compressed backing. No hard point may push the centre. Hold the glass when withdrawing the carrier.
2. With the lens board still removed, compare the ground surface to the transferred rail datum. Require agreement within 0.02 mm including uncertainty after three installations. Check at centre and edges. A printed fixture alone cannot establish focus.
3. On an independent optical rail support the lens, receiver and body. Open the shutter according to its manual and focus wide open at infinity using a collimator or a distant high-contrast subject. Measure actual seating distance and sweep rear projections through focus. Verify centre and corner detail with a loupe. Record results in the [optical log](../docs/measurements.csv).
4. Machine the measured interface only after reviewing the joint, clearances and engagement. Use the [register calculation](review.md). Refit the receiver with positive retention and independent support. Repeat infinity, near-focus and uniform-field tests. **Do not load film while the mount relies on tape or an unsupported adhesive joint.** Close the shutter before removing the screen.

## 5 · First exposures

1. In a changing bag prepare a short sacrificial light-leak strip and an unexposed control from the same stock if available. Fit the real back. Cap the lens and illuminate each seam for 60 seconds. Compare processed borders against the dark control. Seal leaks and repeat before a full roll. Extra strips and processing are outside the one-roll allowance.
2. Use a tripod or rigid bench with the lens supported. Load fresh film with the shutter closed. Advance beyond the fogged leader using the measured loading distance from the dummy roll. Set ISO on an external meter. Set speed and aperture manually. Use a separate finder or a marked static scene. The compact finder is optional.
3. Start with a flat detailed subject at infinity, wide open and at f/8. Repeat on a flat near target within the measured focusing range. Include a uniform field and a capped frame. Log each exposure **before** advancing. Use the measured 67 mm pitch and stop before end tension. Actual yield depends on leader usage.
4. Rewind without forcing. If full return is uncertain, open only in darkness. Request develop-only, uncut negatives. Scan the entire 65 mm aperture and borders. Compare corner detail, gaps, fog and scratches. Preserve failures and process notes before repeating on another roll.

Only after repeatable panoramas proceed to [mixed-format edge tests](../formats/README.md), [finder calibration](../compact/README.md) and [electronic controls](../controller/README.md). Manual winding remains the reference measurement.
