# GNSS Ledger EU (EU rebrand of `geospace-code/georinex`)

- **Product name:** GNSS Ledger EU
- **Fork:** `ashwinsriramoju296/georinex-eu`
- **Upstream:** https://github.com/geospace-code/georinex
- **Buyer value:** Turns RINEX 3 epoch headers into GPS week/seconds-of-week and gap evidence for GNSS and timing operators.
- **Licence:** MIT. Notice kept: Copyright (c) 2015 Michael Hirsch. Upstream licence file is unchanged. This fork does not claim original authorship of the upstream code.
- **Licence class:** closed-allowed (MIT: closed service allowed, notice kept, no original authorship claimed)
- **What changed versus upstream:** Added EU-REBRAND.md, RINEX epoch helpers in eudeploy/rinex_epoch.py (epoch-line parser, GPS week/seconds-of-week conversion, epoch gap detection) and a unittest suite in eudeploy/test_rinex_epoch.py, plus a Dockerfile. Upstream code and licence are unchanged.
- **EU selling note:** Sold to EU GNSS reference-station operators and telecom timing teams (Galileo-era timing audits) that need epoch QA logs kept in the EU.

## Upgrade and test
- Module: `eudeploy/` (see file list in the commit).
- Run the test locally: `python3 -m unittest discover -s eudeploy -p "test_*.py" -v`
- `Dockerfile` is committed. It was NOT built here: no Docker daemon is available in this environment.
