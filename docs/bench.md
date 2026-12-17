# First experiments

The decision after this round is whether to machine a lens board and powered back. All thresholds below are provisional. No hardware results have been recorded.

## Parts to source

| Quantity | Part | Selection criterion |
|---|---|---|
| 1 | Complete Mamiya Press 50/6.3 with focusing assembly | Borrow or inspect first. Verify shutter, aperture, infinity stop and release access. |
| 1 set | Sliding optical rail, lockable board, bellows or dark cloth | Independent adjustment of board distance and tilt |
| 1 each | Ground glass, 10× loupe, depth gauge, shim stock | Ground face toward lens at emulsion datum. Aim for 0.01 mm gauge resolution and verify with a reference block. |
| 1 set | Flat-field source, contrast target, calibrated photometer | Uniform illumination verified before testing |
| 1 each | Black removable gate, polished plate, spring support, baffled door | No burrs or exposed fasteners in film path |
| 2 rolls | Scrap 135 film and fresh negative film | Use scrap before live exposures |
| 1 set | Manual rewind fork, slip clutch, take-up spool, metering sprocket | Verify tooth pitch and wrap against sacrificial film |

Obtain local quotes for lens service, machining and processing separately. A supplier must be able to return uncut film and scan a full 65 mm image. Keep scans of the borders for spacing measurements.

## A · Lens board

1. Mask a ground glass to 65 × 24 mm. Mark centre and corners. Square the stage and align the axis through the centre. Set the lens to infinity and focus by moving the board against a distant target or collimator.
2. Repeat registration from both directions three times. Record spread, datum description and instrument uncertainty. Reject a setup with more than 0.03 mm repeat spread before judging the lens.
3. Sweep the entire focus range. Record the closest rear clearance to masks and baffles. Require positive clearance after subtracting measured assembly play and measurement uncertainty.
4. Shoot a uniform field wide open, at f/8 and at f/11. Use a linear photometer at the image plane or calibrated linear scans with response correction. Record loss as log2(centre/corner) using background-subtracted intensities. Sample equal patches just inside each corner. Rotate the fixture 180° to isolate uneven illumination.
5. Photograph a flat resolution target at centre and corners at a common focus. Record the finest resolved line pairs/mm. For initial screening require no hard cutoff, ≤2 EV worst corner loss at f/8 and ≥20 lp/mm in each corner at f/8. If one side fails, recheck tilt and repeat before rejecting the sample.

## B · Film back

1. Use dummy film. Inspect rails under magnification and measure emulsion location relative to the calibrated plane at centre, four corners and four edge midpoints through a removable front fixture. Use a non-contact probe or characterize probe pressure. Repeat at start, middle and end of roll. Target ±0.05 mm.
2. Mark successive gate edges on scrap film. Run standard pairs, panoramic pairs and both mixed transitions at least ten times each. Measure the actual unexposed gaps. Target 2.0 ±0.5 mm with zero overlaps or torn perforations. Check scratches with grazing light.
3. Cap the lens. Expose each seam to bright light for 60 seconds with fresh film loaded. Process alongside a dark control from the same roll. Inspect borders for fog. Repeat with the door latched after several opening cycles.
4. Shoot three full rolls with recorded subject distances, apertures and frame order. Include infinity detail, close targets and evenly lit walls. Count complete frames, verify spacing and compare centre and corner scans. Retain negatives for repeat assessment.

## C · Powered follow-up

Start with an RP2040 development board, quadrature encoder and current-limited brushed DC drive. Measure winding force with a spring scale at both spool extremes. Use torque = force × radius to select gearing. Size the driver after measuring motor stall current at the chosen supply voltage. Confirm jam shutdown on dummy film before using live stock.

Test depleted battery, door opening, interrupted advance, format changes during wind and a blocked sprocket. Require release inhibition whenever position is unknown. Recheck spacing over 20 rolls before committing to a PCB. For shutter trials compare each sensor's integrated signal with the calibrated reference exposure, targeting ±0.3 EV across the gate.
