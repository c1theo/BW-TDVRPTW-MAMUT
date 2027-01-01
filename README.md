# BW-TDVRPTW-MAMUT: 41 Verified Duration-Improved Solutions on ANR-MAMUT Lera2026 (TDVRPTW, n = 800 and 1,000)

**Author:** Theo Coleman (CTO, BespokeWorks AI Ltd, https://bespokeworks.ai)
**Upstream Benchmark Baseline:** `ANR-MAMUT/MAMUT-routing-Lera2026` commit `a743af5f6c3aa4559f9a93a7eeb7e56b23d6675b` (29 December 2026)
**Evaluation Profile:** `td-binary64-exact-v1` (Duration objective, exact rational arithmetic)
**Artifact License:** MIT for all published solution files, verification logs, and the standalone exact rational checker (see `LICENSE`). The solver source code for BespokeWorks AI's proprietary Route5 routing engine is intentionally kept private and is not distributed in this repository.

---

## Executive Summary & Full Disclosure

These 41 solutions are better than the public table on 29 December (HEAD `a743af5f6c3a`), by total duration only (11 use strictly fewer vehicles, 1 matches route count, and 29 use additional vehicles within the official hard fleet cap of 200 at n=800 and 250 at n=1,000), while across the full 192-instance large suite (n = 800 and 1,000) our single fixed-configuration 1-core solver trails the cumulative multi-algorithm public table by an average gap of +3.41% in Track B (240 s, best of 2 seeds: +1.53% on S1, +3.88% on S2, +3.71% on S3).

Key verified figures across all 192 large-scale (`n = 800` and `n = 1,000`) `TDVRPTW` instances (`S1`, `S2`, and `S3`):

- **41 / 192 (21.4%) Duration Improvements Over the 29 December Public Table (`a743af5f6c3a`):**
  - **`S2` (a = 2.0, standard rush-hour, 120 instances):** **22 / 120** improvements (`11/60` at `n=800`, `11/60` at `n=1,000`), saving **13,332.54 duration units** (best single gain: **`-5.06%`** / `-1,767.27` units on `Lera-RC2_10_3-S2`). On `RC2`, the engine beats the 29 December table on **13 / 20 (65%)** instances (`-0.28%` class mean, `-0.51%` median).
  - **`S1` (a = 1.5, mild rush-hour, 36 instances):** **13 / 36 (36.1%)** improvements across all 6 geometry classes (`C1`, `C2`, `R1`, `R2`, `RC1`, `RC2`), including `5/6` (`83.3%`) on `RC2` (`-1.23%` class mean, best **`-4.01%`** on `Lera-RC2_8_5-S1`).
  - **`S3` (a = 4.0, severe rush-hour, 36 instances):** **6 / 36 (16.7%)** improvements (best **`-2.94%`** on `Lera-RC2_10_10-S3`).
  - **Sub-60s Mode (`Track A`, 55 s, 1 core, 1 seed):** Sets **4 / 192** duration improvements in under 55 seconds (`Lera-RC2_8_7-S2`, `Lera-RC2_10_1-S2`, `Lera-RC2_8_5-S1`, `Lera-RC1_8_1-S1`).
- **Total Duration Saved Across the 41 Improved Instances:** **21,480.66 units** (358.01 vehicle-hours at 1 unit = 1 minute).
- **100% Dual Exact Rational Verification:**
  1. Official `mamut-routing-lib 0.13.0` (`td-binary64-exact-v1`, `backend="python"`): **576 / 576 runs (100%)** feasible (360 on `S2` + 216 on `S1+S3`).
  2. Zero-shared-code independent exact rational verifier (`scripts/independent_tdvrptw_checker.py`): **100% PASS** on all 41 solutions (maximum discrepancy vs official evaluator `4.366e-11`, exact `0.0` on 24 of 41 records).
- **Where the Fixed 1-Core Configuration Trails:** Losses concentrate on wide/unconstrained time-window classes (`RC1`, `R1`, `C2`), leading to the overall `+3.41%` 192-instance Track B average gap (`+1.53%` `S1`, `+3.88%` `S2`, `+3.71%` `S3`).

## Repository Contents (Verification & BKS Artifacts Only)

- `mamut_solutions/TDVRPTW/<S1|S2|S3>/n=<800|1000>/<instance>.sol.json`: All 41 winning solutions in `ANR-MAMUT/MAMUT-routing-Lera2026` canonical JSON layout (`{"routes": [...]}`).
- `mamut_solutions/Lera2026-c1theo-41-solutions.zip`: Single-file ZIP archive of all 41 canonical `.sol.json` files (SHA-256: `1d47ae16ee8e9f67132e7f13b96aa89e160779aaf434726eb29525b93cc02f28`).
- `mamut_solutions/values.csv`: Complete verification table with listed cost, new cost, gain %, route counts, and per-file SHA-256 hashes.
- `solutions/`: All 41 winning `.sol` files (`Route #k: ...`).
- `scripts/independent_tdvrptw_checker.py`: Standalone zero-shared-code exact rational TDVRPTW feasibility and Duration verifier (`fractions.Fraction`).
- `results/`: Full per-run CSV and summary JSON verification logs covering all 576 runs across `S1`, `S2`, and `S3`.
- `SHA256SUMS.txt`: Complete SHA-256 integrity manifest of all repository files.

## Complete Registry of All 41 Verified Duration-Improved Solutions

Sorted by relative Duration improvement over the 29 December public table (`ANR-MAMUT/MAMUT-routing-Lera2026` HEAD commit `a743af5f6c3a`):

| # | Instance | Scen | n | Class | Listed (`a743af5f`) | New Exact Cost | Saved | Gain | Routes (Before -> After) | Run |
|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1 | `Lera-RC2_10_3-S2` | S2 | 1000 | RC2 | 34,952.40 | 33,185.13 | -1,767.27 | **-5.06%** | 32 -> 33 | track_b_240s (s42) |
| 2 | `Lera-RC2_8_7-S2` | S2 | 800 | RC2 | 26,731.54 | 25,461.13 | -1,270.41 | **-4.75%** | 27 -> 25 | track_b_240s (s42) |
| 3 | `Lera-R2_8_3-S2` | S2 | 800 | R2 | 29,835.91 | 28,557.97 | -1,277.94 | **-4.28%** | 28 -> 28 | track_b_240s (s101) |
| 4 | `Lera-RC2_8_5-S1` | S1 | 800 | RC2 | 34,242.52 | 32,869.58 | -1,372.94 | **-4.01%** | 26 -> 30 | track_b_240s (s42) |
| 5 | `Lera-RC2_10_10-S3` | S3 | 1000 | RC2 | 28,563.24 | 27,724.19 | -839.05 | **-2.94%** | 22 -> 25 | track_b_240s (s42) |
| 6 | `Lera-RC2_10_7-S2` | S2 | 1000 | RC2 | 38,949.23 | 37,900.77 | -1,048.46 | **-2.69%** | 25 -> 30 | track_b_240s (s101) |
| 7 | `Lera-RC2_10_5-S2` | S2 | 1000 | RC2 | 45,002.50 | 43,889.05 | -1,113.45 | **-2.47%** | 30 -> 32 | track_b_240s (s101) |
| 8 | `Lera-RC2_8_2-S2` | S2 | 800 | RC2 | 29,582.77 | 28,901.82 | -680.95 | **-2.30%** | 28 -> 33 | track_b_240s (s101) |
| 9 | `Lera-R1_8_1-S2` | S2 | 800 | R1 | 52,222.48 | 51,081.59 | -1,140.89 | **-2.18%** | 84 -> 88 | track_b_240s (s101) |
| 10 | `Lera-RC2_10_1-S1` | S1 | 1000 | RC2 | 58,039.51 | 56,850.60 | -1,188.91 | **-2.05%** | 35 -> 36 | track_b_240s (s101) |
| 11 | `Lera-R1_8_5-S2` | S2 | 800 | R1 | 42,655.16 | 41,793.70 | -861.46 | **-2.02%** | 81 -> 83 | track_b_240s (s101) |
| 12 | `Lera-RC2_10_1-S2` | S2 | 1000 | RC2 | 53,756.72 | 52,828.91 | -927.81 | **-1.73%** | 33 -> 44 | track_b_240s (s42) |
| 13 | `Lera-RC2_8_10-S2` | S2 | 800 | RC2 | 21,474.56 | 21,123.94 | -350.62 | **-1.63%** | 18 -> 22 | track_b_240s (s42) |
| 14 | `Lera-RC2_10_5-S1` | S1 | 1000 | RC2 | 48,744.16 | 47,951.88 | -792.28 | **-1.63%** | 31 -> 32 | track_b_240s (s101) |
| 15 | `Lera-R1_8_5-S1` | S1 | 800 | R1 | 48,122.98 | 47,480.67 | -642.31 | **-1.33%** | 79 -> 78 | track_b_240s (s42) |
| 16 | `Lera-R2_10_1-S2` | S2 | 1000 | R2 | 67,186.06 | 66,453.41 | -732.65 | **-1.09%** | 40 -> 48 | track_b_240s (s101) |
| 17 | `Lera-RC2_10_10-S2` | S2 | 1000 | RC2 | 31,128.13 | 30,799.41 | -328.72 | **-1.06%** | 20 -> 24 | track_b_240s (s101) |
| 18 | `Lera-R1_8_1-S3` | S3 | 800 | R1 | 46,077.57 | 45,594.35 | -483.22 | **-1.05%** | 93 -> 100 | track_b_240s (s42) |
| 19 | `Lera-RC2_8_1-S1` | S1 | 800 | RC2 | 40,006.74 | 39,601.80 | -404.94 | **-1.01%** | 32 -> 34 | track_b_240s (s101) |
| 20 | `Lera-RC2_10_1-S3` | S3 | 1000 | RC2 | 51,255.62 | 50,774.28 | -481.34 | **-0.94%** | 42 -> 50 | track_b_240s (s101) |
| 21 | `Lera-R1_8_1-S1` | S1 | 800 | R1 | 56,793.69 | 56,341.68 | -452.01 | **-0.80%** | 81 -> 80 | track_b_240s (s101) |
| 22 | `Lera-R2_8_10-S3` | S3 | 800 | R2 | 25,437.29 | 25,241.68 | -195.61 | **-0.77%** | 22 -> 28 | track_b_240s (s101) |
| 23 | `Lera-RC2_10_2-S2` | S2 | 1000 | RC2 | 43,625.78 | 43,349.91 | -275.88 | **-0.63%** | 34 -> 37 | track_b_240s (s42) |
| 24 | `Lera-RC2_8_5-S2` | S2 | 800 | RC2 | 29,269.93 | 29,089.74 | -180.20 | **-0.62%** | 24 -> 30 | track_b_240s (s101) |
| 25 | `Lera-R2_10_5-S3` | S3 | 1000 | R2 | 51,902.25 | 51,629.10 | -273.14 | **-0.53%** | 38 -> 41 | track_b_240s (s101) |
| 26 | `Lera-RC2_10_6-S2` | S2 | 1000 | RC2 | 41,662.66 | 41,493.11 | -169.54 | **-0.41%** | 27 -> 35 | track_b_240s (s42) |
| 27 | `Lera-C1_10_5-S2` | S2 | 1000 | C1 | 117,466.54 | 116,999.43 | -467.11 | **-0.40%** | 112 -> 108 | track_b_240s (s101) |
| 28 | `Lera-C1_8_5-S1` | S1 | 800 | C1 | 92,500.51 | 92,230.98 | -269.53 | **-0.29%** | 87 -> 84 | track_b_240s (s101) |
| 29 | `Lera-R1_10_1-S2` | S2 | 1000 | R1 | 76,388.41 | 76,183.89 | -204.52 | **-0.27%** | 108 -> 110 | track_b_240s (s42) |
| 30 | `Lera-C2_8_1-S1` | S1 | 800 | C2 | 82,082.11 | 81,862.54 | -219.56 | **-0.27%** | 27 -> 25 | track_b_240s (s101) |
| 31 | `Lera-C1_10_1-S2` | S2 | 1000 | C1 | 124,414.78 | 124,083.98 | -330.81 | **-0.27%** | 119 -> 116 | track_b_240s (s101) |
| 32 | `Lera-RC1_8_1-S1` | S1 | 800 | RC1 | 42,187.80 | 42,075.93 | -111.87 | **-0.27%** | 80 -> 82 | track_a_55s (s42) |
| 33 | `Lera-R2_8_4-S2` | S2 | 800 | R2 | 22,122.43 | 22,070.36 | -52.07 | **-0.24%** | 18 -> 23 | track_b_240s (s42) |
| 34 | `Lera-C1_8_1-S3` | S3 | 800 | C1 | 90,181.64 | 89,985.43 | -196.21 | **-0.22%** | 98 -> 94 | track_b_240s (s42) |
| 35 | `Lera-RC2_8_10-S1` | S1 | 800 | RC2 | 24,202.63 | 24,159.55 | -43.08 | **-0.18%** | 16 -> 18 | track_b_240s (s42) |
| 36 | `Lera-R2_8_1-S1` | S1 | 800 | R2 | 47,374.47 | 47,311.25 | -63.21 | **-0.13%** | 29 -> 33 | track_b_240s (s101) |
| 37 | `Lera-RC2_8_1-S2` | S2 | 800 | RC2 | 36,350.28 | 36,306.70 | -43.57 | **-0.12%** | 29 -> 34 | track_b_240s (s42) |
| 38 | `Lera-C1_8_5-S2` | S2 | 800 | C1 | 89,390.26 | 89,299.97 | -90.28 | **-0.10%** | 90 -> 86 | track_b_240s (s101) |
| 39 | `Lera-RC2_8_4-S2` | S2 | 800 | RC2 | 18,421.91 | 18,403.99 | -17.92 | **-0.10%** | 18 -> 23 | track_b_240s (s42) |
| 40 | `Lera-C1_10_1-S1` | S1 | 1000 | C1 | 130,666.26 | 130,556.49 | -109.77 | **-0.08%** | 118 -> 116 | track_b_240s (s101) |
| 41 | `Lera-C1_10_5-S1` | S1 | 1000 | C1 | 123,072.30 | 123,063.15 | -9.15 | **-0.01%** | 108 -> 107 | track_b_240s (s101) |

## Independent Verification Instructions

### 1. Official `mamut-routing-lib` 0.13.0 Exact Rational Checker

```bash
mamut-routing check --backend python \
  /path/to/MAMUT-routing-Lera2026/TDVRPTW/S2/n=1000/Lera-RC2_10_3-S2.vrp.json \
  mamut_solutions/TDVRPTW/S2/n=1000/Lera-RC2_10_3-S2.sol.json
```

### 2. Standalone Independent Exact Rational Checker

```bash
python scripts/independent_tdvrptw_checker.py \
  /path/to/MAMUT-routing-Lera2026/TDVRPTW/S2/n=1000/Lera-RC2_10_3-S2.vrp.json \
  /path/to/MAMUT-routing-Lera2026 \
  solutions/Lera-RC2_10_3-S2.sol
```

## Provenance and Attribution

- Benchmark instances and baseline BKS archive: `ANR-MAMUT/MAMUT-routing-Lera2026` (Pichon, Rascoussier, Billot, Fahed, Olteanu, Sevaux, Solnon, 2026; MIT License).
- Underlying base coordinates and time windows: Gehring and Homberger (1999).
- Time-dependent speed model: Ichoua, Gendreau, and Potvin (2003); five-period skeleton: Dabia et al. (2013).
- New solutions and verification artifacts: Theo Coleman, BespokeWorks AI Ltd (`https://bespokeworks.ai`, `theo@bespokeworks.ai`).
