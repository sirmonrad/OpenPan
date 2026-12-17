# OpenPan

An open hardware project for a repairable 35 mm film rangefinder that can switch between **65 × 24 mm** panoramas and **36 × 24 mm** frames on one roll.

**OpenPan 0.2 · manual transport study.** The 27-part assembly adds cassette supports, rewind, a film-driven measuring dial, seals and a Mamiya Press adapter blank. [Calibrate the transport and lens seat](cad/README.md#measure-film-travel) before live-film trials. Physical fit, light sealing and optical performance remain unverified.

[Explore the prototype](cad/README.md) · [Download STEP](cad/out/OpenPan.step) · [Browse part meshes](cad/out)

![OpenPan exploded mechanical assembly](cad/assembly.png)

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
