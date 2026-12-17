# OpenPan 0.3 · optical bench

[Installed STEP](out/installed.step) · [Finder STEP](out/finder.step) · [Mechanical meshes](out) · [Calculated targets](targets.csv) · [Record observations](observations.csv)

![Removable experimental finder on the manual film back](installed.png)

The lower windows form an open sports finder for composition. The upper glass plates form a separate 1× coincidence rangefinder. Move your eye between them. The rocker is a manual input for measuring the linkage the lens will need. No cam connects it to the focus ring yet. The stand has flat feet for temporary clamping to the top plate, without fasteners. Its tall open shape allows access to the mirror and measuring instruments.

## Framing through the lower windows

Centre one eye at (0, 52, −20) mm in the camera coordinate system. Align the rear opening with the outer edges of the front opening. At z = −5 and +25 respectively, the openings are 19.5 × 7.2 and 58.5 × 21.6 mm. For a rectilinear 50 mm lens at infinity, the full width indicates the 65 mm panorama. The four short tabs indicate the edges of a 36 mm frame. The camera still exposes the full gate.

The frame is fixed. At 1 m the simplified model predicts a 55.575 × 20.52 mm panoramic outline centred 2.34 mm below the infinity mark. Compare with a gridded target on ground glass. Measure eye placement sensitivity, real entrance pupil position, lens barrel intrusion and distortion. The model ignores depth separation between eye and entrance pupil and assumes unit focusing. Do not extrapolate its close-up framing to a different lens.

## Rangefinder geometry

Viewed from above, +Z points toward the subject. Look along +Z from behind the splitter at x = −28 and y = 76. Align a distant vertical edge with the same edge seen through the reflected path.

```text
       direct ray                        auxiliary ray
           ↓                                   ↓
           /   ←──────── 56 mm ─────────────   /
       splitter                         moving mirror
           ↓                             lever toward rear
          eye
```

Use a nominal 18 × 12 × 1 mm partially reflecting plate and a same-size first-surface mirror. The STEP includes glass envelopes. Only the stand, pivot and rocker are exported for printing. Align the reflecting planes at z = 10 and 45° to X at infinity. The reference model neglects substrate refraction, ghosting and adhesive thickness. Confirm coating orientation with a single-edge reflection before bonding. Blacken stray-light surfaces and test contrast under a temporary hood.

The stand provides a fixed splitter pad and a pivot hole. Dry-fit a low-friction pivot, secure the mirror to the rotating platform with a temporary jig and support the rocker separately during adjustment. The CAD cap contacts the top edge of the mirror. Do not load thin glass with a spring or drive a lens from it. Design a rigid carrier around the measured optic before loading the linkage. Check vertical coincidence with shims under the fixed optic.

For target distance D along the splitter axis, mirror rotation is half of atan(56/D). The reflection angle changes twice as fast as the mirror. The 20 mm arm moves toward negative X by 20 sin(rotation). Thin-lens extension is f²/(D−f). Distances are idealized from a shared reference plane. Real lens principal planes, mirror location and sample-specific focusing travel must be measured independently.

## Decide whether the cam is feasible

1. Clamp the rig and check infinity on ground glass at full aperture. Zero the mirror with a distant object or a collimator. Record the dial-indicator reading at the arm tip.
2. At 5, 3, 2, 1.5 and 1 m, where the actual lens permits, focus on ground glass. Record focus-ring angle and barrel extension. Adjust the reflected image to coincidence and measure lateral arm motion. Repeat three times approaching from each direction. The 0.8 m row is a stress case only.
3. At 1 m the nominal extension is 2.632 mm and tip travel is 0.559 mm. Between 1 and 1.2 m the local ratio is about 0.20 mm of lever movement per mm of extension. The earlier 0.030 mm registration-plus-focus budget therefore allows at most about 0.006 mm of follower error there if registration consumes none of it. Use a micrometre-resolution indicator. Measure backlash before considering a printed cam.
4. Fit the cam to observed focus-ring angles and tip readings. Reserve intermediate distances for blind tests. Reject a linkage that cannot repeat within the remaining focus budget. Try a longer arm or a preloaded precision pivot if needed. Avoid cutting a production cam from the theoretical table.

## Reproduce

Use the [CAD environment](../cad/README.md#rebuild) from the repository root. Run without Python optimization so geometry assertions remain enabled.

```sh
python finder/optics.py
python finder/rig.py
python cad/preview.py --finder
python -m unittest discover -s finder
```

The generator checks the five stand components against each other and all 27 camera parts at infinity, 2 m and 0.8 m, then reads both STEP files back. The STEP files show infinity. These sampled checks exclude a donor lens, clamps, electronics, tolerances and fingers operating the dial. Recheck access after mounting.
