# OURANOS · IRIS × Flywheel (*Mapping the Universe*)

Public, reproducible cross-match and visual-index bridge connecting **OURANOS** and **OURANOS · IRIS** to the [Mapping the Universe](https://flywheel.paradigma.inc/g/2a1283d1-0b15-488a-84bf-0670285be93c) research graph on Flywheel.

## Summary

- **OURANOS v8.2 (`ouranos_crossmatch_flywheel.json`):** `5,009` unconfirmed Gaia DR4 astrometric/RVS dark-companion candidates in the unified registry (`batches: 187`, `0 / 8` exact overlap against Flywheel's listed contested, upheld, refuted, and withdrawn compact-companion IDs).
- **OURANOS · IRIS (`iris_roman_pid_overlap.json`):** `586` Roman WFI Level-3 composite plates (plus `700` JWST and `6` Hubble plates) covering the same commissioning programs targeted in Flywheel's *Strong gravitational lenses in Roman imaging* branch:
  - PID `1020`: `171` plates
  - PID `1089`: `91` plates
  - PID `1062`: `71` plates
  - PID `1061`: `51` plates
  - PID `1084`: `41` plates
  - PID `1060`: `19` plates
  - PID `1023`: `5` plates

## Repository Layout

- `ouranos_crossmatch_flywheel.json` — Live cross-match, gate counts, contamination log, and 13 headline mass-gap leads.
- `iris_roman_pid_overlap.json` — Roman WFI PID plate counts and Abell 3128 (`054m53x62y40`) match records.
- `nodes/ouranos_compact_objects_node.md` — Draft child node for parent `bf858067-caf6-4af6-9e91-5034f946cc66`.
- `nodes/iris_roman_lenses_node.md` — Draft child node for parent `7e3a9d07-f7bd-44d1-8ae0-9178915eee4b`.
- `scripts/verify_overlap.py` — One-command reproduction script pulling directly from the public upstream JSON files.

## Reproduce

```bash
python3 scripts/verify_overlap.py
```

## Upstream Sources

- OURANOS Portal: https://mjsechrest2.github.io/ouranos-celestial-forensics/
- OURANOS Repo: https://github.com/mjsechrest2/ouranos-celestial-forensics
- IRIS Portal: https://mjsechrest2.github.io/iris-jwst-gallery/
- IRIS Repo: https://github.com/mjsechrest2/iris-jwst-gallery

## Caveats

- All OURANOS entries are unconfirmed candidates requiring independent spectroscopic, radial-velocity, or light-curve follow-up.
- Unconstrained negative `fluxratio_g` values are explicitly flagged via `fluxratio_unconstrained_neg`.
- Earlier OURANOS batches (73–96) include `1,003` rows with `null` `ra_deg`/`dec_deg`.
- All IRIS plates are non-photometric arcsinh HDR visualizations built from public NASA/STScI MAST Level-3 data with no synthetic objects or generative AI fill.
