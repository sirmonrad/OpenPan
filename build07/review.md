# Donor selection and engineering review

## Lens decision

Borrow a complete Mamiya-Sekor 50 mm f/6.3 **Press / Universal** taking lens with working leaf shutter, focus mechanism, aperture, locking receiver and release. A lens cap, rear film adapter or detachable optical finder is not a receiving bayonet. Check the [Mamiya lens manual](https://www.cameramanuals.org/mamiya_pdf/mamiya_universal_lenses.pdf) and [system brochure](https://www.pacificrimcamera.com/rl/02625/02625.pdf) against photographs of the actual item. Prefer a removable spare receiver or parts body. Avoid dismantling a working collectible just to test registration.

Why this lens first? Its native wide film coverage and built-in shutter make a full-width exposure plausible without a body shutter. On a centred 65 mm gate a 50 mm rectilinear lens gives about 66° horizontal coverage, versus 71.7° for the XPan 45. A 69.29 mm minimum circle alone does not establish corner quality. Evaluate at infinity, 2 m and the real near stop. The 0.8 m CAD case is a mechanism stress test. Both dealers below specify 1 m minimum focus.

| Evidence | Decision |
|---|---|
| [Kamerastore](https://kamerastore.com/en-us/products/mamiya-50mm-f6-3-sekor-mamiya-press) lists 90 × 70 mm, 611 g and four elements. [Wide Angle](https://wide-angle.nl/shop/mamiya-sekor-50mm-f6-3-lens-with-finder-50mm-for-mamiya-universal-press/) lists 92 × 71 mm, 800 g including finder and eight elements. | The weight descriptions include different accessories and the optical claims conflict. Record the actual sample, centre of gravity and rear sweep. Do not design from either listing. |
| [UsedPhotoPro](https://usedphotopro.com/mamiya-50mm-f63-sekor-lens-universal-press-w-viewfinder-uup-06-1001-4-10623-f7fb9d6c) describes debris despite an operational grade. [Another used set](https://www.ebay.com/itm/336903959550) showed a $369.90 asking price with finder. | Require transmitted-light photos and shutter timing before buying. Treat listing prices as historical comparisons. |
| [Body listing](https://www.ebay.com/itm/336900310928) is described as a Super 23 body. [Mount data](https://35mm.org/mounts/mamiya-press) gives 60.1 mm while [owner measurements](https://www.photo.net/forums/topic/161903-anybody-with-a-mamiya-press-that-can-give-me-a-measurement/) refer to other faces. | Verify that receiver, lock, hardware and seating surfaces are present and removable. The listing gives no guarantee of a usable donor. |

Keep a Mamiya TLR 55 mm taking assembly as a fallback only after designing a focusing extension. The [45 mm 645 candidates](../docs/lenses.csv) still require shutter and coverage work. A lens substitution also changes the finder and exposure assumptions.

## Measurements before releasing metal parts

- Photograph serial number, bayonet tabs, locking action, rear element and release. Test all intended shutter settings with a timer. Record sticking blades and repeatability. Require ±0.3 EV relative to the selected speed for live tests.
- Measure receiver underside to actual front seating face, tab engagement, lock clearance, bolt circle, release travel, barrel diameter versus Z, and rearm travel. Verify nothing contacts the gate, parked masks, grip or finder throughout focusing and shutter operation. Check both direct view and the secondary rangefinder ray. A 92 mm diameter envelope reaches X = −46, exactly the nominal inner edge of the grip. Interference depends on the Z bands. The CAD adapter alone cannot settle it.
- Measure infinity register R with the ground glass. Measure the installed board face B, receiver stack T and desired shim S. Machine blank length **R − B − T − S**. The placeholders give 60.1 − 33 − 6 − 0.5 = 20.6 mm. Increasing shim on a fixed blank moves the lens farther from film. If the stack demands a negative length, revise the interface. Record three remounts. Require registration repeat spread no greater than 0.03 mm and positive mechanical clearance after subtracting play and measurement uncertainty.
- The Ø64 annulus exceeds the 58 mm board height. Its nominal wall is 5 mm. There is no validated fixing pattern. For scale, 0.611 kg at an **assumed** 50 mm moment arm gives roughly 0.30 N·m static torque before handling loads. Measure actual torque. Support the lens throughout testing. Do not suspend the camera from the adapter.

## Risk register

| Priority | Failure | Evidence required to close |
|---|---|---|
| Block live film | Receiver loosens or rear element strikes housing | Positive mechanical retention, supported test stand, full sweep and measured clearance |
| Block live film | Film not flat or rail damage | Sheet 1 inspection, nine loaded readings at three roll fills and clean sacrificial strip |
| Block live film | Fog through unused shafts, board holes or seams | Sealed interfaces and processed dark control comparison |
| Block live film | Take-up jams or fails to rewind | Three successful dry rewinds, no leader tape, dark unloading contingency |
| Block production | Shallow gate and grip counterbores leave raised heads | Measure actual screw OD and height, improve seats if needed. No sanding of film rails to compensate |
| Block production | Chassis print warps or journals bind | Datum inspection after finishing, measured axial play and reamed trial coupon. Review deep bores for machining access |
| Block switching | Edge spread consumes nominal gap | Measure both half-widths on negatives. Apply [spacing compensation](../formats/README.md) and repeat all four transitions |
| Block integrated electronics | Sensor and magnet exceed 3.5 mm headroom | Fit measured sensor stack, test magnet and direction, compare against manual advance. Use external rig for testing |
| Block coupled focusing | Mirror backlash or front barrel occlusion | Grid comparison at multiple distances and measured follower repeatability before adding a cam |
| Block powered winding | No qualified motor clutch, limit switches or independent power cut | Complete [separate motor protocol](../controller/drive.md) with unloaded fixture and scrap stock |

### Tolerance policy

All dimensional inspection limits are starting engineering targets, not claims about fabrication accuracy. Consider signed stack error and gauge uncertainty together. At f/6.3, a 0.020 mm geometric blur allowance implies about 0.126 mm total defocus near infinity. A 0.05 mm film deviation plus 0.02 mm screen transfer error leaves 0.056 mm for registration, focus setting and residual errors combined. This estimate ignores field curvature and optical aberrations. Use the tighter [f/4 study](../docs/study.md) if changing lenses.
