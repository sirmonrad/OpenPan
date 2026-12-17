# OpenPan

An open hardware project for a repairable 35 mm film rangefinder that can switch between **65 × 24 mm** panoramas and **36 × 24 mm** frames on one roll.

**OpenPan 0.4 · exposure controls and motor experiments.** A rear panel adds three physical keys and a shutter-speed recommendation from an external incident sensor. The camera still uses manual exposure and a fixed 65 mm gate. Motor testing is separate and disabled by default.

[Panel and build guide](controller/README.md) · [Installed STEP](controller/installed.step) · [KiCad board](controller/panel.kicad_pcb) · [Motor trial](controller/drive.md)

![Rear view of the manual camera with experimental controls](controller/installed.png)

[Finder study](finder/README.md) · [Film encoder](electronics/README.md) · [Manual film back](cad/README.md)

CAD checks and host simulations pass. The optics, mechanism and electronics still need physical testing. Use scrap film first.

![Mixed format film strip with distances between frame centres](docs/spacing.svg)

## Start here

- [Engineering study](docs/study.md) compares existing designs and explains the proposed architecture.
- [Lens shortlist](docs/lenses.csv) records field of view, evidence and the next check for each candidate.
- [Prototype and test plan](docs/bench.md) specifies parts, measurements and release criteria.
- [Measurement log](docs/measurements.csv) provides a shared data format.

The first build pairs a removable lens board with a manual panoramic film back. This lets us measure corner quality, registration and film handling before designing a coupled finder or committing to a production mount.

## Reproduce the calculations

Run from the repository root with Python 3.10+ and its standard library.

```sh
python3 tools/geometry.py
python3 -m unittest discover -s tools
```

The first command prints the gate diagonal and horizontal angles, then regenerates the spacing diagram. The tests cover all format transitions, every eight-frame format sequence, invalid inputs and the nominal 45 mm field of view.

## Contribute

The most useful first contribution is a measured lens sample. Follow [the bench protocol](docs/bench.md), include uncertainty and a link to a full-frame scan, and submit a pull request with a new row in the log. Report failures too. Keep third-party CAD out of the tree unless its provenance and redistribution terms are documented.

OpenPan is independent of Hasselblad and Fujifilm. Proposed licences for original contributions are CERN-OHL-S-2.0 for hardware, GPL-3.0-only for software and CC BY-SA 4.0 for documentation. These remain proposals pending maintainer adoption. No project-wide licence has been granted yet.
