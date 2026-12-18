# OpenPan Classic

A repairable, dedicated **65 × 24 mm** panoramic camera for 135 film. The goal is a low rectangular body, a single panoramic finder, manual scale focus, mechanical wind and rewind, and a battery-independent shutter.

**0.9 engineering trial** · [Classic drawings, checks and build sequence](classic/README.md) · [Roadmap](ROADMAP.md) · [Contribute](CONTRIBUTING.md)

No physical roll has been verified. Start with the Classic gate. The earlier switchable cameras and two-sheet trial below remain reference designs.

## Earlier prototypes

**OpenPan 0.8 · manufacturing trial.** A fixed 65 × 24 mm prototype tests a two-sheet film gate against a machined alternative. The sub-$500 body target remains unverified. No physical roll has been tested.

[0.8 trial](manufacture/README.md) · [Manual STEP](manufacture/out/manual.step) · [Quote worksheet](manufacture/quotes.csv) · [Roadmap](ROADMAP.md) · [Contribute](CONTRIBUTING.md)

The 0.8 chassis and gate use a new M2.5 pattern. Use this pair together. The 0.7 instructions still cover film handling, calibration and donor inspection.

**OpenPan 0.7 · first-roll build pack.** Start with a manual panoramic back. The package reconciles all 51 CAD objects with sourcing notes, includes three printable calibration tools and defines checks before loading fresh film. The donor receiver and load-bearing joint remain unverified.

[Build pack](build07/README.md) · [Parts and costs](build07/bom.csv) · [Inspection drawings](build07/drawings.pdf) · [Assembly guide](build07/assembly.md) · [Risk register](build07/review.md)

## Compact body · 0.6

The new layout combines framing and rangefinding in one housing and adds a ribbed grip, thumb support and lower rear controls. The 51-part CAD assembly measures 168 × 95.3 × 74.7 mm with the adapter blank and no lens. Physical fit and optical performance still need bench testing.

[Compact build guide](compact/README.md) · [Panorama STEP](compact/out/panorama.step) · [Standard STEP](compact/out/standard.step) · [Revised body meshes](compact/out)

![OpenPan compact body, CAD render without a lens](compact/front.png)

## Dual-format bench · 0.5

Two pivoting masks select standard or panoramic framing. The Pico reads the lever positions, shows the finder cue and calculates film travel for the next frame. Advance and shutter release remain manual. The compact body requires a separate encoder fit check.

[Build and calibration guide](formats/README.md) · [Standard STEP](formats/out/standard.step) · [Panorama STEP](formats/out/panorama.step) · [Dual-format firmware](electronics/dual.py)

![Standard and panoramic mask positions viewed from the lens side](formats/positions.png)

**Check projected edges before live use.** The blade dimensions depend on an assumed exit pupil. [Shadow estimates](formats/shadow.csv) show possible overlap with some lenses.

[Exposure controls](controller/README.md) · [KiCad board](controller/panel.kicad_pcb) · [Single-format motor trial](controller/drive.md)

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

OpenPan is independent of Hasselblad and Fujifilm. [Licensing](LICENSE.md) covers original hardware under CERN-OHL-S-2.0, software under GPL-3.0-only and documentation under CC BY-SA 4.0, with shared modules and third-party material identified separately.
