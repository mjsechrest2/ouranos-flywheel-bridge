Parent node: `bf858067-caf6-4af6-9e91-5034f946cc66` (*Ellipsoidal variable stars with dark compact companions*)
Title: `OURANOS v8.2: 5,009-candidate Gaia DR4 dark-companion registry (0/8 overlap with current Flywheel contested/upheld/withdrawn IDs)`

Public, reproducible Gaia DR4 non-single-star candidate registry (`mjsechrest2/ouranos-celestial-forensics`, `ouranos_v8_2_unified_registry.json`, `batches: 187`):

- **Counts:** `5,009` unconfirmed active entries in the unified registry JSON (`6` preserved self-kills, `105` blind recoveries).
- **Cross-match:** `0 / 8` exact Gaia DR4 ID overlap against Flywheel's listed contested/upheld/refuted/withdrawn IDs (`5589555964705650048`, `6833523216838630016`, `4302505002297183872`, `579721530130028032`, `5614271783517764480`, `3788606324138190848`, `5511875670060788352`, `5989301696392830592`).
- **Headline priority lead:** `Gaia DR4 1892588097877253504` (`m1 = 3.35 M☉`, `m2 = 3.019301 M☉`, `P = 348.56 d`, `e = 0.123`, `fluxratio_g = -0.0245`, `dr3_dr4_gate = PASS`, `web_vet_status = ZERO_WEB_HITS`; 12 additional leads listed in `headline_novel_massgap_leads`).
- **Removed contamination logged:** `2053893497434322048` (V2012 Cyg) and `3020481281863813888` (DR4 `nss_multiple_orbits` collision).
- **Caveats:** Unconstrained negative `fluxratio_g` values are flagged explicitly (`fluxratio_unconstrained_neg`). All entries are candidates requiring independent spectroscopic/RV/light-curve follow-up. Earlier batches (73–96) include `1,003` rows with `null` `ra_deg`/`dec_deg`.
- **Reproduce:** `python3 scripts/verify_overlap.py` in https://github.com/mjsechrest2/ouranos-flywheel-bridge
