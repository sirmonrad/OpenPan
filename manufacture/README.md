# OpenPan 0.8 · fixed panoramic manufacturing trial

[28-part assembly](out/manual.step) · [Chassis](out/chassis.stl) · [Back](out/back.stl) · [Cutting files](out) · [Quote worksheet](quotes.csv) · [First-roll sequence](../build07/assembly.md)

This is a lower-cost experiment for the first 65 × 24 mm roll. The [dual-format study](../compact/README.md) remains the long-term design. This variant omits the masks, finder, grip, panel, powered drive and associated mounting features. Use an external meter, manual dial and independently supported lens. The adapter blank is still provisional. No hardware was purchased or tested.

## What to quote

Request one set, finished dimensions in mm, no scaling. The five DXFs describe cut outlines. Specify material, thickness, kerf compensation, deburring, final flatness and inspection separately. Ask for the as-cut and finished cost as separate lines. The DXF files do not describe the surface finish or stock thickness.

| Profile | Trial material and stock | Acceptance after finishing |
|---|---|---|
| [Rail](out/rail.dxf) | 1.50 mm flat aluminium, film side | 65 × 24 aperture ±0.05, two smooth lands 1.50 wide, no raised edges |
| [Spacer](out/spacer.dxf) | 1.50 mm matching aluminium, lens side | Opening 65.60 × 24.60, centred on rail within 0.10 per axis |
| [Pressure plate](out/pressure_plate.dxf) | 1.50 mm smooth metal, quote on same sheet if feasible | 76 × 33 R2, flat within 0.03 and polished film face |
| [Door seal](out/door_seal.dxf) | 0.8 mm opaque foam trial | 0.60 installed, continuous compression and no adhesive squeeze-out |
| [Lens board](out/lens_board.dxf) | 4.00 mm aluminium, **quote only** | Verify receiver, bore, clearances and load path first |

Ask for a second price on the [single machined gate](out/single_gate.step) with identical final thickness and aperture tolerances. It retains the shallow perforation relief. Keep all finish buildup inside the tolerance. For both designs require 3.00 ±0.02 total thickness and ≤0.02 mm clamped rail coplanarity as initial targets. These are engineering goals. Commercial sheet stock may require finishing or selection. Reject heat distortion, taper that changes the aperture, burrs, reflective surfaces inside the light path and coatings that shed onto film.

## Changes to the 0.7 instructions

1. Print the [coupon](../build07/fixtures/coupon.stl) first. Use the plain 0.8 chassis and back in this directory. The old compact chassis has the wrong pilots. Preserve the rail datum, opaque walls and pin bores. Trial fit and ream journals individually. The STEP includes pad and seal volumes at installed thickness. Use compliant material.
2. Follow [the manual transport sequence](../build07/assembly.md) without the grip, feet, mask levers or electronics. Use A01–A23 from the [parts list](../build07/bom.csv) except A16, A17 and A21. Replace A03 and A19 as below. The smooth plain body needs a stable fixture on the bench.
3. **Replace all four gate screws.** Use M2.5 × 8 with heads no larger than Ø4.50 × 2.50. The 0.8 gate has Ø2.80 through holes at X = ±36 and Y = ±20.75. Start with Ø2.05 pilot holes in the pillars for M2.5 × 0.45, confirming tap size and thread strength in a coupon. Engagement is nominally 5 mm. An unshifted nominal head clears centred 35 mm film by 1.00 mm and the outer sheet edge by 0.50 mm. Measure actual clearance across full lateral play. Do not use the recessed M3 pattern on sheet 1 of the older drawings.
4. Insert the spacer first from the rear and the rail second, keeping the slotted layer against the film. The screw heads clamp both layers. Do not add adhesive thickness. The stack extends from Z = 0 to +3. The four screws alone do not ensure alignment.
5. Before fitting the board, insert the [stepped plug](out/alignment.stl) from the lens side. Its small end faces the film. Check the two steps measure 64.9 × 23.9 and 65.5 × 24.5. Each side has only 0.05 nominal clearance. Sand or machine to size, verify squareness and never force the plug. Lightly clamp the sheets diagonally, remove the plug toward the lens and measure the actual registration. Ensure both layers contact the pillars without rocking.
6. Measure film position with the [probe and screen fixtures](../build07/README.md). Check the film-contact lands across the aperture and over the screw areas. The 68 × 4.5 relief slots have rounded ends and leave 1.5 mm webs. Inspect for buckling, trapped dust, sharp edges at the slot ends, film sinking into the relief and light leaking between sheets. If it fails, swap the pair for the 0.8 single gate on the same chassis. Repeat all checks.
7. Require absolute loaded film displacement plus uncertainty ≤0.05 mm at nine points and three fill levels. Check thirty advances, all 66.5–67.5 mm, and three rewinds without scratching. Confirm positive receiver retention, independently supported lens and light-tightness before a live roll. Retain the [donor checks](../build07/review.md) and [trial log](../build07/log.csv).

## Can the mechanical body cost less than $500?

**Unverified.** The one-off planning range is **$283.30–767.90**, with a midpoint of **$525.60 before extras**. The target includes the receiver, shims and an allowance for joint hardware and independent support. It excludes the lens and lens service, test equipment, film, processing, electronics, finder, dual-format parts and unpaid personal time. For an actual build include freight, taxes, minimums, failed prints, paid labour and incremental tooling. No supplier has quoted this revision.

The [worksheet](quotes.csv) uses whole-line USD totals. It inherits the previous estimates for shared parts. New estimates assume in-house printing, batching and viable flat profiles. In particular A03 changes from $65–200 to a **hypothesis** of $25–75, saving $82.50 at the midpoint if flatness survives cutting. Replacing it with the older machining allowance raises the trial midpoint to $608.10. The entire 0.7 first-roll budget includes different items and is not a comparable baseline.

At the midpoint, the receiver accounts for $79.90. A documented, already-owned compatible receiver brings the cash midpoint to $445.70, leaving less than $54.30 for all extras. If purchasing the receiver, the other lines must save more than $25.60 plus extras against the midpoint. Prioritise the gate, roller pair and supported mount quotes. Do not reduce the flatness or retention requirements to hit the budget.

Copy the worksheet once per option. Enter extended costs in actual_line_usd including minimum order quantities, and put dated supplier or reuse evidence in the next column. Enter zero only for documented reuse or included charges. Complete the extras row even if it is zero. Keep personal information and confidential quotes out of public commits.

```sh
python manufacture/cost.py /tmp/trial.csv --init
# Fill in the copy, then recalculate
python manufacture/cost.py /tmp/trial.csv
```

The calculator refuses a complete verdict if a line is blank. It will report $500 exactly as at or above the target. An accepted quote is still distinct from a paid, functioning build.

## Reproduction

Use the [CAD environment](../cad/README.md#rebuild). Run `python manufacture/gate.py` from the root to regenerate the manufacturing files. Use `python scripts/check.py` for regression tests and temporary geometry validation. The gate generator checks nominal assembly interference, film and cassette envelopes, screw-head volumes, seated plug clearance, STEP validity and the geometry of each reimported DXF. It cannot predict threading strength, sliding friction, warping, light leaks or optical performance.
