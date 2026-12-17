# Can we build a dual-format rangefinder?

**Decision for the first prototype** — build a film back and adjustable optical bench in parallel. Borrow a complete Mamiya Press 50 mm f/6.3 if available. Defer the permanent mount until a sample passes the coverage and clearance tests. Keep a second path open for a 45 mm lens because the 50 mm loses about 5.6° of horizontal view.

## What to preserve

[Hasselblad’s history](https://www.hasselblad.com/about/history/xpan/) dates the Fuji collaboration to 1998. The defining feature is the extra width of exposed film. A panorama uses 1,560 mm² versus 864 mm² for a standard frame, an increase of 80.6%.

The [XPan II manual](http://xpan.free.fr/HTMLobj-577/xpan_ii_user_manual.pdf) and [system catalogue](http://xpan.free.fr/HTMLobj-637/X_Catalogue_English.pdf) set the following benchmarks. These are comparison points for OpenPan.

| System | XPan II | OpenPan development decision |
|---|---|---|
| Film | Mixed formats, 20 panoramic exposures on a 36 roll, pre-wind into body | First measure usable length and fogged leader on each stock. Prototype conventional manual advance. Evaluate pre-wind after spacing tests. |
| Optics | 30/5.6, 45/4 and 90/4, coupled rangefinder | Target the field of the 45 first. Use a removable board and scale focus for early exposures. |
| Exposure | Centre-weighted TTL, aperture priority and manual, 8 s to 1/1000 s plus B | Start with an external meter and a serviced leaf shutter. Automatic exposure needs measured control of shutter duration. |
| Body | 166 × 82 × 51 mm, 735 g without batteries | Measure assembled depth and mass with the chosen lens separately. Aim below 175 mm body width and 800 g body mass. |

## Existing designs inspected

The linked revisions identify the file inventories. Counts include variants. For body measurements download the linked binary STL and run `python3 tools/mesh.py path/to/file.stl`. Spans are axis-aligned X/Y/Z in file coordinates. STL carries no explicit units. Millimetres are plausible from the film scale. A part envelope excludes separate covers and controls.

| Reference | Evidence | Engineering use and limits |
|---|---|---|
| [Oxygen](https://github.com/Panomicron/Oxygen/tree/36f44156be010772e25d8ac3e5e8e381c5e21e49) | 23 STEP and 46 STL files including sprocket and back plate. [Normal body](https://github.com/Panomicron/Oxygen/blob/36f44156be010772e25d8ac3e5e8e381c5e21e49/CAMERA%20PIECES/External%20pieces%20-%20HP%20High%20Reusability%20PA%2012%20recommended/Normal/Body.stl) spans 162.495 × 83.536 × 41.173. | Best starting reference for a 65 mm gate. Compare sprocket support and pressure plate with our design. Repository carries GPLv3. Review obligations before adapting. |
| [Denis Aminev’s Infidex mirror](https://github.com/max05210238/Infidex_176_V/tree/651dad40f8586cb567cfb983e49d530053a57b65) | 66 STLs, no STEP found. [Unibody v2](https://github.com/max05210238/Infidex_176_V/blob/651dad40f8586cb567cfb983e49d530053a57b65/STL/Body/BODY_UNIBODY_ver2.stl) spans 178.954 × 48.468 × 67.000. | Its 72 mm frame makes it useful for studying chamber placement. Original attribution and redistribution notice needs separate review. |
| [Infidex remix](https://github.com/acornelissen/Infidex_176_v_IDENTIDEM_design_remix/tree/ab603d84bb5be1896100150eb11d24ac33083f3d) | STEP assembly, Fusion files including counter train, printed parts | Inspect the sprocket counter for backlash. README describes informal permissions and requests retaining NOTICE. Avoid relicensing the CAD. |
| [Chromium](https://github.com/Panomicron/Chromium/tree/ccf471dff67971131e2fbf17c9160cd6599b8f21) | 3MF housing parts and Nano Every Fusion model | Packaging reference for electronics. Verify electrical interfaces separately. |

No upstream design files are included here. Only the two linked body meshes were dimensionally inspected. No assembly fits have been verified.

[Holmium](https://www.panomicron.com/projects) documents three rangefinder designs, including a sliding element and remaining light leaks. [Y-Pan](http://lucuslanders.com/y-pan) illustrates repeated mechanical revisions. [BeerPAN](https://petapixel.com/2026/02/10/beerpan-35mm-slr-makes-panoramic-film-photography-accessible/) offers a waist-level SLR alternative. An optical rangefinder avoids mirror clearance and keeps eye-level framing possible with compact rear elements.

## Optical budget

For a centred gate the extreme ray reaches a radius of 34.645 mm. The ideal minimum circle is √(65² + 24²) = 69.289 mm. If the lens axis can move 0.5 mm in any direction, budget at least 70.289 mm diameter before allowing for falloff. A nominal 56 × 41.5 mm 645 frame has a diagonal of only 69.70 mm. Format labels alone cannot establish compatibility.

The [lens table](lenses.csv) uses the rectilinear infinity approximation 2 atan(65 / (2f)). A 45 mm lens matches the horizontal view of 24.92 mm on standard film. The vertical field stays that of a 45 mm lens. Measure distortion, mechanical clipping and field curvature separately.

A first-order defocus estimate gives blur diameter ≈ axial error / f-number near infinity. At f/4 a 0.020 mm blur allowance gives 0.080 mm total axial error. Allocating ±0.050 mm to film displacement leaves only 0.030 mm worst-case for registration and focusing together. Test at full aperture to expose errors hidden at f/11. Revisit this budget for fast lenses.

## Internal layout and interfaces

Viewed from the back with the door removed. The sketch shows connectivity only.

```text
 [rangefinder window] ----- adjustable baseline ----- [finder + frame lines]
 [cassette]--guide--|14.5|     36 mm     |14.5|--sprocket--[take-up]
                    |<------- 65 mm --------->|
 [rewind clutch]    [removable film rail insert]       [motor below spool]

 Side section from scene to photographer
 lens / leaf shutter -> shimmed board -> baffle -> sliding masks
 -> emulsion (z = 0) -> film base -> sprung pressure plate -> door
```

Set x along film travel, y up and positive z toward the scene. The gate centre is the origin. Panorama edges sit at x = ±32.5 and y = ±12 mm. Two blades each cover 14.5 mm for the narrow format. Check shadows at the real blade-to-film distance and ensure blades never touch film. Measure board-to-emulsion registration at infinity for each lens. Store shim thickness and closest rear-element clearance with each board.

A preliminary width allocation of 65 mm gate + two 28 mm chambers + two 12 mm guide zones + two 4 mm walls totals 153 mm. That leaves 22 mm under the proposed ceiling for everything else along x. These are allowances. Measure actual cassettes, loaded spool, hinge, grip and drive before cutting metal.

## Mixed-format transport

![Frame positions](spacing.svg)

For centred masks, advance by half the previous width plus half the next width plus the desired clear gap. With 2 mm separation, standard pairs need 38 mm, mixed pairs 52.5 mm and panoramic pairs 67 mm. At [4.75 mm nominal perforation pitch](https://en.wikipedia.org/wiki/135_film), 14 holes give 66.5 mm. An integer-hole stop cannot implement all three distances exactly.

After exposure, advance to the next standard centre. If the photographer chooses panorama, add 14.5 mm immediately before firing and lock selection during this move. This permits free changes before commitment. Measure the extra release delay. A faster alternative locks the next format at wind time. Stop if blade position or travel is uncertain. Persist the last completed exposure and pending movement so a power interruption cannot silently double expose film.

An eight-tooth metering sprocket with 256 decoded counts per revolution would resolve 38/256 = 0.1484 mm per count. Round cumulative targets to avoid systematic drift. Slip, backlash and motor coast still require measurement. Keep take-up torque independent of displacement sensing.

Twenty panoramas occupy 20 × 65 + 19 × 2 = 1,338 mm between outer edges. Thirty-six standard frames occupy 1,366 mm. The 28 mm difference is the loading margin relative to a standard sequence, assuming identical usable film. Leader, trailer and sensor offsets determine actual yield.

## Development priorities

1. Prove film handling and image quality using the [bench plan](bench.md).
2. Add driven transport, masks and interlocks. Require all four transitions to pass before adding pre-wind.
3. Prototype a split-image optical finder with an adjustable cam. Compare focus against the film plane at 1, 2, 5 m and infinity within the chosen lens range. Check near-field framing with a graduated target. Require repeatable results after lens changes.
4. Evaluate electronically timed leaf shutters against a dedicated wide focal-plane mechanism. A body shutter must clear the full gate. Test five photodiodes across the plane for timing and spatial variation. A mechanical donor alone cannot promise aperture priority.
5. Freeze interfaces only after repeat builds. Publish native CAD, neutral exports, schematics, service procedures and calibration fixtures. Require three independent assemblies before declaring a reproducible release.
