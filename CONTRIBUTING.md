# Contributing to OpenPan

Start with the [roadmap](ROADMAP.md) and [open issues](https://github.com/sirmonrad/OpenPan/issues). The first milestone is an independently measured, full-width film exposure. A failed trial with measurements is useful.

## Pick a contribution

- **Without a camera**, check the drawing stack, inspect one DXF against its STEP counterpart or reproduce a test failure.
- **With a Press lens**, record the exact variant, seating datum and three measurements in the [optical log](docs/measurements.csv). Obtain permission before disassembling borrowed hardware.
- **With shop access**, quote both gates or run the [scrap-film protocol](build07/assembly.md). Include stock, finish, uncertainty and failures. Remove names, addresses, order details and confidential pricing from attachments.

Use the issue form to describe the result. For a change, branch from main, keep one engineering question per pull request and link the relevant issue. Preserve older revision directories as references. Describe compatibility changes to shafts, threads, film position, mounting surfaces and software interfaces.

## Check a change

Use Python 3.12 and the pinned CadQuery version. Run from the repository root.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r cad/requirements.txt
python scripts/check.py
```

For firmware alone, run `python -m unittest discover -s electronics` with the standard library. The [panel guide](controller/README.md) includes KiCad 9 checks. Regenerate changed outputs using the relevant directory README. Inspect Git changes before committing. Neutral exports may contain timestamps. Include editable sources, test evidence and only the affected exports. Use millimetres, X along travel, Y up, positive Z toward the scene and the emulsion at Z = 0.

## Rights and evidence

Submit only work you can share under the [applicable project licence](LICENSE.md). Identify upstream sources, licence terms, attribution and changes. Link to third-party CAD and manuals if redistribution rights are unclear. Record modification dates and the hardware source location in derivatives. Include a scan only if you have the right to publish it.

Separate calculation, CAD fit, bench observations and developed-film results. Never call a mechanism physically verified on the strength of software tests alone.
