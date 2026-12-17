# OpenPan 0.7 · first-roll build pack

**Build the manual 65 × 24 mm back first.** A successful trial produces uncut negatives with measured spacing, sharp corners and no scratches or fog. The 0.6 camera is still a CAD prototype. No donor fit, shop quote, physical measurement or test exposure has been certified.

[Parts list](bom.csv) · [Supplier evidence](sources.csv) · [Budget](budget.csv) · [Four drawing sheets](drawings.pdf) · [Fixture files](fixtures) · [Assembly sequence](assembly.md) · [Donor and risk review](review.md) · [Trial log](log.csv)

Use the [0.6 panoramic STEP](../compact/out/panorama.step) as the nominal geometry. Its 51 named objects each appear once in the 60-line BOM. The [standard STEP](../compact/out/standard.step) has the same objects in the second mask position. A name in the objects column identifies a CAD solid. Blank cells cover additional hardware, consumables, labor or tools. Neither model includes a working receiver or the user’s actual lens.

## Spending decisions

Prices in USD, US-market research snapshot dated 17 December 2026 using the workspace clock. Indexed pages may be older. Recheck availability and delivered price before purchasing. No orders placed.

| Scope | Priced subtotal | Unpriced work |
|---|---:|---|
| A · manual back | $263.20–888.00 | Assembly and finishing labor |
| B · optics | $505.10–718.09 | Receiver retention and support, possible lens service |
| C · bench and one roll | $40.99–98.99 | Measurement tools and exposure kit |
| **First roll, A–C** | **$809.29–1,705.08** | **B05, B08, C03, C04** |
| D · switching masks | $46–166 | Detents and bearing fit |
| E · finder | $36.60–148 | Glass pair and optical fixture |
| F · controls | $58.05–144.95 | Sensor and display mounts |
| **All six groups** | **$949.94–2,164.03** | **Nine unpriced lines** |

These are partial planning subtotals. They exclude freight, tax, duties, rejected parts, extra rolls, labor and motor development. The example donor listing alone showed $66 shipping. B03 and B04 account for $438.90–464.09. Borrowing a matched lens and intact receiving mount is the highest-value way to test feasibility. Confirm the lender permits any disassembly first.

- **Listing** records a vendor price visible in the search snapshot. C06 is a starting rate. Ask the lab for uncut negatives and confirm B&W processing and return postage.
- **Reference** records a used asking price, historical price or unavailable item. These figures do not establish inventory.
- **Allowance** is a design estimate for one prototype. Supplier names are leads. Get actual quotes, especially for the gate, roller pair, board and adapter. The listed quantities count pieces or sets as described, without minimum order multiples.
- **Quote** means the subtotal excludes that line. Enter actual costs in a working copy, change the basis and regenerate budget.csv.

## Three printable tools

| Tool | Purpose | Files |
|---|---|---|
| Bore coupon | Check pin and screw clearances before printing the shell | [STEP](fixtures/coupon.step) · [STL](fixtures/coupon.stl) |
| Probe plate | Locate a depth probe at nine positions with the door closed | [STEP](fixtures/probe.step) · [STL](fixtures/probe.stl) |
| Screen carrier | Replace the door and hold ground glass against the rails | [STEP](fixtures/screen.step) · [STL](fixtures/screen.stl) |

Use opaque, stable material. Orient the probe with the broad flat face on the bed and the carrier with its raised boss up. The dimensions are in mm and include the assembled Z offset. Place on the print bed without scaling. Print the coupon in the actual body material and matching hole orientation. A printed plate locates the probe. Establish accuracy independently using a calibrated stand and reference block.

## Reproduce the checks

Use the [CAD environment](../cad/README.md#rebuild) plus ReportLab for the drawing generator. Run from the repository root with assertions enabled.

```sh
python build07/audit.py
python build07/fixtures.py
python build07/drawings.py
```

The audit reconciles BOM identifiers to both STEP inventories and recalculates quantity-weighted costs. The fixture generator checks nominal collisions on the assembled body with the appropriate modules removed, nine Ø4 mm access paths, a 73 × 31 × 2 mm glass envelope and STEP readback. The carrier and probe are separate installations. No checks include donor lens geometry or confirm preload. The A4 sheets use nominal 1:1 vector views. Verify the horizontal and vertical scale bars. Treat these as first-article inspection drawings, not a released production drawing set.
