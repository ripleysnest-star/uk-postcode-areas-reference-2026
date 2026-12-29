# Reference Data and Validator

This repository contains machine-readable postcode area files and a zero-dependency validator that splits any valid UK postcode into area, district, sector, and unit parts.

## Repository Files

- `uk-postcode-areas-2026.csv`: CSV table with `area_code`, `primary_town_or_area`, and `uk_region`.
- `uk-postcode-areas-2026.json`: JSON array matching the CSV table.
- `uk_postcode.py`: dependency-free Python validator and outward/inward parser.
- `index.html`: static browser postcode decoder.

## Sample Area Entries

| Area code | Primary town or area | UK region |
|---|---|---|
| `AB` | Aberdeen | Scotland |
| `B` | Birmingham | West Midlands |
| `BT` | Belfast and Northern Ireland | Northern Ireland |
| `CF` | Cardiff | Wales |
| `LA` | Lancaster and South Lakes | North West |
| `SW` | South West London | London |
| `ZE` | Shetland | Scotland |

## Canonical Links

- Outward districts: [UK Postcode Districts Directory](https://askpostcode.co.uk/postcode-districts)
- Stamp duty guide: [UK Stamp Duty Calculator (2026)](https://askpostcode.co.uk/stamp-duty-calculator)
- Council tax guide: [Council Tax Band Guide (2026-27)](https://askpostcode.co.uk/council-tax-2026-27)
