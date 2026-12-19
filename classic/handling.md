# Classic · handling and sight trial

![Raised frame sight and illustrative barrel](out/front.png)

The body uses the Classic gate, a ribbed front grip and a removable direct-view frame sight. This bench trial tests finger clearance, framing and sight height. The render adds an illustrative lens and lettering. Both STEP files retain the blank adapter and legacy advance for packaging only. Do not mount an unsupported lens or load fresh film.

[Rear view](out/rear.png) · [Low assembly](out/handling_only.step) · [Raised assembly](out/raised_only.step) · [Frame calculations](out/finder.csv)

## Which height works?

![Barrel obstruction in the two sights](out/visibility.png)

A Ø92 mm cylinder centred on the optical axis from Z 54 to 124 mm represents a deliberately conservative lens envelope. The illustration uses a stepped barrel. The cylinder is a separate clearance test, independent of the illustrated shape. Neither represents measurements of a specific donor.

| Version | Eye Y | Overall body height including sight | 50 mm lower ray margin | Use |
|---|---:|---:|---:|---|
| Low | 54 | 96.5 | −24.38 | Handling comparison only |
| Raised | 84 | 126.5 | +5.62 | First framing test |

The low version obscures about 14.6% of the intended finder area under this assumption. This says nothing about vignetting on film. The tall version clears the assumed barrel at the nominal eye, but exceeds the original 90 mm height goal. Keep it detachable. For a lower production body measure the actual barrel radius versus Z at both focus limits before positioning a separate optical finder.

## Build a dry mockup

1. Print the [revised chassis](out/chassis.stl), [grip](out/grip.stl), [low sight](out/sight.stl) and [raised sight](out/raised.stl) in mm. Pair with the [0.8 back](../manufacture/out/back.stl) and [Classic gate](out/gate.step). Verify clear bores and remove burrs. Keep both frame openings unobstructed.
2. The new chassis has two Ø2.5 top pilots at X −42 and +18, Z 6, depth 4. Check the actual screw engagement on a coupon. Tap for M3 only if verified. The base is 3 thick with Ø3.4 clearance. Trial M3 × 6 screws with heads ≤6 mm. Check bottoming and the remaining blind floor. Never drill through the roof.
3. Temporarily tape the grip to the front face centred at X −64, Y 0, Z 29. Allow for tape thickness. Do not lift the camera by the grip or finder. Check access to rewind and wind and verify that the back comes off.
4. Clamp the body and independently support a cardboard cylinder at the assumed coordinates. Locate the viewing point at X −12, Z −18 and the selected Y. The eye is 10 mm behind the rear opening. Start with the raised sight. Check corners against a grid, repeat with glasses, then try the low sight and record what disappears.

## Calibrate before selecting a lens

The exported sights target 95% of the width and height at infinity for 50 mm. The front opening is 44.46 × 16.416 at Z 18. The rear opening is 17.2 × 7. These are empty frames with no magnification or coupled focus. At other focal lengths rebuild the aperture using the matching focal parameter. The 45 and 47 mm calculations describe alternative apertures, not zoom settings on the printed part.

The CSV shifts are first-order offsets at the front frame for a target on the taking axis at a given distance from the eye. Positive X follows film travel, positive Y points up. With the raised sight at 1 m the axis projects 0.432 mm right and 3.024 mm down in model coordinates. Compare with the ground glass at infinity, 2 m and actual close focus. Record four edge errors and pupil position. Require 92–98% linear coverage in both directions at infinity. Recheck with the real hood and lens extended. Eye displacement, refraction and entrance pupil location are unmeasured.

## Reproduce

Run from the repository root in the CAD environment. Blender 4.3 is optional for the illustrations. Use a fresh mesh directory for each height. Replace 30 with 0 for the low version.

```sh
python classic/handheld.py
python classic/visibility.py
python scripts/check.py
folder=$(mktemp -d)
python classic/preview.py "$folder" 30
blender -b -t 3 -P classic/render.py -- "$folder"
```

The two renders appear in the mesh directory. The regular check regenerates both STEP assemblies in temporary storage and tests all six nominal sight cones against the housing and barrel.

### Check a real donor profile

Copy [profile.csv](profile.csv) and record concentric cylindrical bounds for a single donor at both **near** and **infinity**. At each position cover the entire barrel in contiguous ascending Z intervals, including rings, protrusions and hood. Use the maximum radius per band and a radial allowance for measurement uncertainty and play. Ensure the two envelopes also bound all intermediate focus travel. Start at or forward of the frame plane (Z 18). Run `python classic/profile_check.py your-copy.csv`. A positive margin indicates nominal clearance at that eye height. The script cannot detect missing end sections or verify actual eye placement.
