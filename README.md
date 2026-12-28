# UK Postcode Areas and Format Reference Dataset (2026)

Open CC BY 4.0 reference table of all 124 United Kingdom postcode areas (`AB` to `ZE`), paired with a dependency-free Python postcode validator and interactive decoder.

- **Maintainer:** Ask Postcode (Lake District, UK)
- **Live UK area profiles:** [Ask Postcode](https://askpostcode.co.uk/)
- **Full outward district directory:** [UK Postcode Districts Directory](https://askpostcode.co.uk/postcode-districts)
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)

## What is included

1. `uk-postcode-areas-2026.csv` (124 rows: `area_code`, `primary_town_or_area`, `uk_region`)
2. `uk-postcode-areas-2026.json` (same 124 UK postcode areas in structured JSON)
3. `uk_postcode.py` (dependency-free UK postcode syntax validator and outward/inward parser)
4. `index.html` (static interactive postcode validator and area decoder)

## UK Postcode Anatomy

| Segment | Example (`LA9 4AA`) | Description |
|---|---|---|
| Area | `LA` | One or two letters marking the broad postal city or region (124 areas across the UK) |
| District | `LA9` | Outward code used for local sorting and neighbourhood comparisons |
| Sector | `LA9 4` | Narrows down to roughly 3,000 addresses |
| Unit | `AA` | Pinpoints a street side, terrace, or single large building (around 15 properties) |

## Related Tools on Ask Postcode

- [Ask Postcode home](https://askpostcode.co.uk/)
- [UK Postcode Districts Directory](https://askpostcode.co.uk/postcode-districts)
- [UK Stamp Duty Calculator (2026-27)](https://askpostcode.co.uk/stamp-duty-calculator)
- [Council Tax Band Guide (2026-27)](https://askpostcode.co.uk/council-tax-2026-27)
