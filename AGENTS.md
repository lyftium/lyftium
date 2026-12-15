# lyftium Profile — Agent Guide

Public GitHub profile repository rendered at `https://github.com/lyftium`.

## Files & Verification CLI

| Path | Role |
|---|---|
| `README.md` | Concise cyberpunk researcher profile (`<= 140` lines, centered around `## About me` and 4 benchmark cards) |
| `assets/` | Active SVG header/chart (`cyber-*.svg`) and VERICAD NASA/NIST PNGs (`vericad-*-showcase.png`) |
| `scripts/verify_profile.py` | Cold-start SVG/PNG, 1:1 asset-parity, style, and privacy verifier |

## Verification Command

```bash
python3 scripts/verify_profile.py --out /tmp/lyftium_profile_proof
```

## Non-Negotiable Constraints

- **Stay anonymous under `@lyftium`:** Never publish real names, proprietary drawing numbers, or private repository details.
- **No unreferenced or broken assets:** Every file in `assets/` must be referenced in `README.md` and pass XML/PNG validation.
- **Keep prose crisp & human:** Preserve `## About me`, avoid em-dashes, and keep every metric tied to verified public repos.
