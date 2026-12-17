# OpenPan 0.6 · compact body study

[Panorama STEP](out/panorama.step) · [Standard STEP](out/standard.step) · [Changed meshes](out) · [Parametric source](camera.py) · [Material estimates](stock.csv)

![Front view of the assembled CAD model, showing the hollow adapter, ribbed grip and shared finder](front.png)

The two finder windows now share a single viewing position. The top housing retains the 56 mm optical baseline. A hollow grip on the photographer's right, a thumb pad, shorter keys and a shallow rear cover replace the bench packaging. The adapter is empty. The renders show proposed finishes and lettering. They do not predict the view through the optics.

## Envelope comparison

| Assembled CAD, mm | Width | Height | Depth |
|---|---:|---:|---:|
| [0.5 bench](../formats/README.md) | 168 | 118 | 81.2 |
| 0.6 compact | 168 | 95.3 | 74.7 |
| Reduction | 0 | 22.7 | 6.5 |

These are axis-aligned maximum dimensions of both assemblies with the same adapter blank and without a lens. The 0.6 feet sit at y = −35 and the roof at +60.3. The controls reach z = −21.1 and the adapter ends at +53.6. Screw heads, cables, adjustment hardware and the external Pico are excluded. The bounding-box volume drops by about 26%. The actual usable space and finished mass depend on packaging.

## Build the changes first as a dry fit

Use the [0.5 film path and masks](../formats/README.md), [0.2 transport](../cad/README.md) and [0.4 UI board](../controller/README.md) unless superseded below. STEP is the full assembly. The eight STL files are the revised housing parts only. All coordinates use mm with the emulsion centre at the origin and positive Z toward the scene.

| Part | Build decision and inspection |
|---|---|
| Chassis | Keep the rail and lens registration datums. Inspect the new finder and grip holes before inserting film. Print in opaque polymer for fit trials. Use the actual gate as a gauge. |
| Grip | Hollow 36 × 59 × 20 with five longitudinal grooves. Install before the cartridge. Fit two low-profile M3 screws from inside the cavity at x = −64 and y = ±15. Head recesses are Ø6 × 1.4 deep. Reject any protrusion into the film chamber. Check the joint for light leaks. |
| Finder bridge | Mount through the Ø3.4 holes at x = ±15, z = 6. The body pilots are Ø2.5 × 4 deep. Check screw length and head clearance before installing the optics. Keep protruding hardware out of the optical cone. |
| Hood | Flat mating surface on the bridge. Temporarily fixture it and accommodate the protruding rear rocker during assembly. A production latch, weather protection and a load-bearing mirror carrier remain open. |
| Back and panel | The new back incorporates the standoffs. Omit the old tray. Use 8.5 mm total-height switches with the same 6.5 × 4.5 lead pitch **instead of the 13 mm parts in the earlier BOM**. Verify switch pin continuity, travel and component drawing. The PCB layout is unchanged. |
| Thumb pad and feet | Temporarily bond the pad to the rear door. Print foot_1 twice and place the centres at x = ±62, y = −33, z = 12. Check stability and both lever stops. Use removable pads for trials. |

The supplied grip pilot and finder holes are nominal tap sizes. Threads and fasteners are not modeled. 3D printing is appropriate for the first check. The monolithic chassis has deep journals, internal recesses and small posts. A machining release would require tool access review, possible separate bearing inserts and dimensional drawings. The [stock table](stock.csv) gives net material volumes from closed meshes. For example, the chassis alone occupies about 104 cm³, equivalent to 281 g in solid material at 2.7 g/cm³. These scenarios exclude stock waste, infill, electronics and all reused parts.

![Rear view of the housing with three keys and raised thumb support](rear.png)

## Finder and controls

The nominal eye is at (−22, 50, −18). The direct path crosses the splitter and the second path reflects off the moving mirror. The front opening at z = 18 is 46.8 × 17.28 mm. Its two pairs of tabs mark a 25.92 mm inner width. Align the rear opening with the front outline. Use the original [coincidence procedure](../finder/README.md) with the [updated framing offsets](framing.csv), which replace the centred stand's parallax values. At 1 m the simplified model shifts the frame +0.792 mm horizontally and −1.8 mm vertically in the front plane. These offsets assume a thin 50 mm lens and ignore axial pupil separation. Verify with a grid at the film plane.

The first lower layout would have intersected the adapter. Raising the assembly 3 mm leaves about 0.82 mm between the lowest nominal ray and the adapter top at its front face. A wider or longer donor barrel may obstruct the view. Check this with the actual lens before attaching the hood. The calculation uses one eye position and ignores refraction, brightness and eye relief variation. The short splitter can create a visible boundary. Focus coincidence remains manually adjusted. No lens coupling or magnifying optics are included.

The small index wheel has a second reference mark on the chassis because the original mark is under the hood. Align the wheel notch to the exposed mark before counting rotations. Allow 3.5 mm between the wheel top and finder floor. A 10 × 3.3 × 10 mm **space allowance** clears the solids. That is the total allowance for magnet, gap, sensor and carrier in that position. No particular breakout has been verified. Keep the bench encoder external or remove the finder for encoder trials until a measured stack fits. Do not rely on the dual-format firmware without encoder feedback.

## Checks and boundaries

1. Reopen the two STEP files and inspect the finder seating faces, optical openings and rear control stack. Print the grip, thumb pad and one cover first. Check that fingers can reach rewind, wind, controls and levers without moving the camera off the eye.
2. Fit the switches and display with insulated leads. Verify the cable exits the bottom relief and the rear door opens. No Pico board, internal power source, display brackets, limit-switch mounts, wiring or motor is included in the envelope.
3. Confirm the adapter and the actual lens leave the intended view clear at infinity and close focus. Inspect the light path with a ground-glass grid. Repeat scratch, edge, spacing and light-leak tests before any live roll. The [0.5 overlap warning](../formats/README.md#optical-limit-to-test-first) still applies.

## Reproduce

Use the [CadQuery environment](../cad/README.md#rebuild). Run from the repository root with assertions enabled.

```sh
python compact/camera.py
python compact/checks.py
python compact/stock.py
```

The generator checks solid validity, enclosure interference, mask endpoints, finder movement at infinity and the 0.8 m stress position, and the direct viewing cone through the adapter plane. It allows the splitter and the frame tabs. Both STEP files must read back with 51 valid solids. Additional checks cover radial control allowances, the encoder volume and foot clearance at 19 lever positions. These checks cover nominal geometry only.

Optional studio images use Blender 4.3. Use a fresh mesh directory.

```sh
python compact/meshes.py /tmp/openpan06-meshes
blender -b -t 2 -P compact/render.py -- /tmp/openpan06-meshes
```
