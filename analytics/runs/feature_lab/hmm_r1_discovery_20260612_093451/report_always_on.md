# HMM campaign — mask `always_on`

> ⚠️ **C1 global fit, LEAK.** perm = «есть ли сигнал», НЕ прод-готовность.

Пар: 5 | таргетов: 25 | фич: 61

## Between-pairs presence (per-pair, без усреднения по парам)

`pairs_present` — в скольки парах фича ≥1 раз в final (из 5). `total_hits` — сумма по (pair×target) из 125. `median_perm` — медиана perm по парам (где фича в final).

| Feature | pairs_present | total_hits | max/pair | median_perm |
|---|---|---|---|---|
| `hmm__hl_rv3_1d_surprise` | 5/5 | 92 | 24 | 0.02832 |
| `hmm__hl_rv3_1d_p2` | 5/5 | 90 | 22 | 0.01367 |
| `hmm__hl_rv3_4h_p0` | 5/5 | 83 | 19 | 0.00763 |
| `hmm__hl_rv3_4h_p2` | 5/5 | 77 | 19 | 0.00755 |
| `hmm__hl_vol2_1d_surprise` | 5/5 | 76 | 20 | 0.01693 |
| `hmm__hl_rv3_4h_surprise` | 5/5 | 74 | 19 | 0.00401 |
| `hmm__hl_trend3_1h_p2` | 5/5 | 73 | 17 | 0.00586 |
| `hmm__hl_trend3_1h_p1` | 5/5 | 71 | 18 | 0.00838 |
| `hmm__hl_vol2_4h_surprise` | 5/5 | 71 | 21 | 0.00748 |
| `hmm__hl_rv3_1d_p0` | 5/5 | 71 | 20 | 0.01236 |
| `hmm__hl_rv3_1d_p1` | 5/5 | 71 | 20 | 0.01159 |
| `hmm__hl_vol2_1h_dwell` | 5/5 | 66 | 23 | 0.01023 |
| `hmm__sm_vol3_1h_phigh` | 5/5 | 64 | 16 | 0.00625 |
| `hmm__hl_rv3_4h_p1` | 5/5 | 64 | 20 | 0.00341 |
| `hmm__hl_trend2_1h_surprise` | 5/5 | 62 | 17 | 0.00208 |
| `hmm__mtf_volagree_1h1d` | 5/5 | 58 | 14 | 0.00600 |
| `hmm__hl_trend2_1h_dwell` | 5/5 | 57 | 16 | 0.01042 |
| `hmm__hl_ret3_1h_entropy` | 5/5 | 56 | 15 | 0.00216 |
| `hmm__hl_rv4_1h_p0` | 5/5 | 54 | 17 | 0.00180 |
| `hmm__hl_rv3_1h_p1` | 5/5 | 51 | 17 | 0.00143 |
| `hmm__mtf_volagree_1h4h` | 5/5 | 51 | 12 | 0.00460 |
| `hmm__mtf_voldiff_1h4h` | 5/5 | 51 | 12 | 0.00356 |
| `hmm__hl_rv4_1h_surprise` | 5/5 | 49 | 14 | 0.00157 |
| `hmm__hl_ret2_1h_entropy` | 5/5 | 48 | 14 | 0.00210 |
| `hmm__hl_vol2_1h_entropy` | 5/5 | 46 | 14 | 0.00079 |
| `hmm__hl_rv2_1h_surprise` | 5/5 | 45 | 12 | 0.00122 |
| `hmm__hl_rv4_1h_p2` | 5/5 | 44 | 13 | 0.00261 |
| `hmm__hl_rv4_1h_p3` | 5/5 | 43 | 15 | 0.00176 |
| `hmm__hl_ret2_1h_surprise` | 5/5 | 42 | 17 | 0.00173 |
| `hmm__hl_rv3_1h_entropy` | 5/5 | 41 | 13 | 0.00270 |
| `hmm__hl_rv3_4h_state` | 5/5 | 37 | 10 | 0.00037 |
| `hmm__hl_rv3_1d_state` | 5/5 | 29 | 7 | 0.00046 |
| `hmm__hl_rv3_1h_state` | 5/5 | 24 | 7 | 0.00017 |
| `hmm__sm_vol3_1h_surprise` | 5/5 | 21 | 6 | 0.00105 |
| `hmm__hl_vol2_4h_phigh` | 4/5 | 62 | 17 | 0.00698 |
| `hmm__hl_vol3_1h_p1` | 4/5 | 56 | 19 | 0.00271 |
| `hmm__sm_vol2_1h_phigh` | 4/5 | 55 | 19 | 0.00534 |
| `hmm__hl_trend3_1h_p0` | 4/5 | 53 | 14 | 0.00599 |
| `hmm__hl_vol3_1h_p0` | 4/5 | 52 | 21 | 0.00225 |
| `hmm__hl_rv2_1h_phigh` | 4/5 | 52 | 14 | 0.00098 |
| `hmm__hl_trend2_1h_phigh` | 4/5 | 48 | 15 | 0.00514 |
| `hmm__hl_rv3_1h_p2` | 4/5 | 35 | 15 | 0.00057 |
| `hmm__hl_rv4_1h_p1` | 4/5 | 22 | 8 | 0.00181 |
| `hmm__mtf_rvstate_1h4h` | 4/5 | 12 | 6 | 0.00021 |
| `hmm__hl_rv3_1h_surprise` | 3/5 | 40 | 14 | 0.00147 |
| `hmm__hl_trend3_1h_surprise` | 3/5 | 40 | 21 | 0.00452 |
| `hmm__hl_vol2_1h_surprise` | 3/5 | 37 | 16 | 0.00189 |
| `hmm__hl_vol3_1h_surprise` | 3/5 | 28 | 11 | 0.00163 |
| `hmm__hl_rv3_1h_expvol` | 3/5 | 25 | 10 | 0.00389 |
| `hmm__hl_rv3_1h_p0` | 3/5 | 21 | 8 | 0.00106 |
| `hmm__hl_ret3_1h_surprise` | 3/5 | 17 | 8 | 0.00082 |
| `hmm__sm_ret2_1h_surprise` | 3/5 | 15 | 8 | 0.00114 |
| `hmm__sm_vol2_1h_surprise` | 2/5 | 4 | 2 | 0.00115 |
| `hmm__hl_vol2_1d_phigh` | 1/5 | 17 | 17 | 0.00984 |
| `hmm__sm_ret2_1h_phigh` | 1/5 | 12 | 12 | 0.00257 |
| `hmm__hl_vol3_1h_p2` | 1/5 | 10 | 10 | 0.00558 |
| `hmm__hl_vol2_1h_phigh` | 1/5 | 3 | 3 | 0.00066 |
| `hmm__hl_ret2_1h_phigh` | 0/5 | 0 | 0 | — |
| `hmm__hl_rv2_1h_expret` | 0/5 | 0 | 0 | — |
| `hmm__hl_rv2_1h_expvol` | 0/5 | 0 | 0 | — |
| `hmm__hl_rv3_1h_expret` | 0/5 | 0 | 0 | — |

## Per-pair топ-3 фичи (по числу таргетов в final)

- **BTC/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(24), `hmm__hl_trend3_1h_surprise`(21), `hmm__hl_rv3_1d_p0`(20)
- **ETH/USDT:USDT**: `hmm__hl_vol3_1h_p0`(21), `hmm__hl_rv3_1d_surprise`(21), `hmm__hl_rv3_1d_p2`(21)
- **SOL/USDT:USDT**: `hmm__hl_vol2_4h_surprise`(19), `hmm__hl_trend3_1h_p1`(18), `hmm__hl_rv3_4h_surprise`(18)
- **BAND/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(23), `hmm__hl_rv3_4h_p1`(20), `hmm__hl_rv3_1d_p0`(19)
- **ZEC/USDT:USDT**: `hmm__hl_rv3_1d_p2`(22), `hmm__hl_vol2_4h_surprise`(21), `hmm__hl_rv3_4h_p2`(19)