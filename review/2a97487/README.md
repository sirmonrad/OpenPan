# Independent review of commit 2a97487: analysis scripts

These scripts back the engineering findings in issues [#6](https://github.com/sirmonrad/OpenPan/issues/6)–[#15](https://github.com/sirmonrad/OpenPan/issues/15). They come from an independent, AI-assisted review of OpenPan 0.8 at commit `2a97487`.

Read the outputs with these limits in mind:

- **No hardware was built or measured.** Every result here comes from inspecting the CAD, a calculation or a simulation.
- **Inputs prefixed `A_` in `calcs.py` are assumptions.** Examples are the PA12 expansion coefficient, slip and the costs. They are not measured data.
- **No lens prescription or exit-pupil data was available.** The mask and vignetting results are sweeps over an assumed exit-pupil distance.

## Contents

| Script | Purpose | Output |
|---|---|---|
| `analysis/step_inspect.py` | Imports `manufacture/out/manual.step` and `compact/out/panorama.step`. Reports bounding boxes, pairwise near-zero clearances and the gate rail's material height across the film path | `out/v08_manual_survey.json`, `out/v08_gate_probe.json`, `out/v06_panorama_survey.json` |
| `analysis/pcb_check.py` | Checks `controller/panel.kicad_pcb` without KiCad: copper connectivity against the assigned nets, plus a coarse 0.2 mm different-net clearance check | stdout |
| `analysis/calcs.py` | Computes depth of focus, the focus budget and a registration Monte Carlo, and estimates lens moment and front-web deflection. Also covers image circle and cos⁴ falloff, mask penumbra, rangefinder tolerance, metering-roller sensitivity, gap Monte Carlo, roll yield, take-up diameter, BH1750 range and cost scaling | `out/calcs.json`, `out/calcs_stdout.txt`, `out/fig_registration_mc.png`, `out/fig_mask_penumbra.png` |
| `analysis/fig_gate.py` | Draws the gate cross-section against ISO 1007 film features | `out/fig_gate_section.png` |
| `analysis/fw_failures.py` | Runs 8 host tests that reproduce firmware failure behaviour in `electronics/` | `out/fw_failures.txt` |

## Run

Use the CAD environment from [CONTRIBUTING.md](../../CONTRIBUTING.md), plus matplotlib (`python -m pip install -r cad/requirements.txt matplotlib`). Run from the repository root:

```sh
python -I review/2a97487/analysis/step_inspect.py . review/2a97487/out
python -I review/2a97487/analysis/pcb_check.py controller/panel.kicad_pcb
python review/2a97487/analysis/calcs.py
python review/2a97487/analysis/fig_gate.py
python -m unittest review/2a97487/analysis/fw_failures.py -v
```

These outputs were produced with Python 3.13.18, CadQuery 2.7.0 (OCP 7.8.1), numpy 2.5.5 and matplotlib 3.11.2. `calcs.py` uses a fixed random seed. Re-running against commit `2a97487` reproduced every JSON output byte-for-byte.

The firmware tests pass only while each failure is present. Once a fix for issue #11 lands, the matching test is expected to fail and should be inverted or removed. These scripts are not part of `scripts/check.py`.

## Licence

The scripts are covered by GPL-3.0-only and the outputs and this README by CC-BY-SA-4.0, as set out in [LICENSE.md](../../LICENSE.md).
