# HMM campaign — mask `ppr_any`

> ⚠️ **C1 global fit, LEAK.** perm = «есть ли сигнал», НЕ прод-готовность.

Пар: 5 | таргетов: 25 | фич: 61

## Between-pairs presence (per-pair, без усреднения по парам)

`pairs_present` — в скольки парах фича ≥1 раз в final (из 5). `total_hits` — сумма по (pair×target) из 125. `median_perm` — медиана perm по парам (где фича в final).

| Feature | pairs_present | total_hits | max/pair | median_perm |
|---|---|---|---|---|
| `hmm__hl_rv3_1d_p2` | 5/5 | 65 | 19 | 0.01260 |
| `hmm__hl_rv3_1d_surprise` | 5/5 | 65 | 15 | 0.04207 |
| `hmm__hl_vol2_1d_surprise` | 5/5 | 59 | 19 | 0.01048 |
| `hmm__sm_vol3_1h_phigh` | 5/5 | 56 | 15 | 0.00853 |
| `hmm__hl_vol2_1h_entropy` | 5/5 | 54 | 13 | 0.00377 |
| `hmm__hl_vol3_1h_p0` | 5/5 | 54 | 16 | 0.00631 |
| `hmm__hl_rv2_1h_phigh` | 5/5 | 54 | 18 | 0.00514 |
| `hmm__hl_trend3_1h_p2` | 5/5 | 54 | 13 | 0.00998 |
| `hmm__hl_ret3_1h_surprise` | 5/5 | 53 | 13 | 0.00779 |
| `hmm__hl_ret3_1h_entropy` | 5/5 | 53 | 13 | 0.00573 |
| `hmm__hl_ret2_1h_surprise` | 5/5 | 52 | 14 | 0.00577 |
| `hmm__hl_rv3_4h_p0` | 5/5 | 50 | 14 | 0.00645 |
| `hmm__hl_rv3_1d_p0` | 5/5 | 50 | 16 | 0.00825 |
| `hmm__hl_trend2_1h_phigh` | 5/5 | 49 | 12 | 0.01103 |
| `hmm__hl_vol2_1h_dwell` | 5/5 | 47 | 17 | 0.00837 |
| `hmm__hl_rv3_1h_state` | 5/5 | 46 | 13 | 0.00052 |
| `hmm__hl_trend2_1h_dwell` | 5/5 | 46 | 13 | 0.00540 |
| `hmm__hl_rv3_4h_p2` | 5/5 | 46 | 12 | 0.00985 |
| `hmm__hl_rv3_1d_p1` | 5/5 | 46 | 16 | 0.00451 |
| `hmm__hl_trend2_1h_surprise` | 5/5 | 45 | 12 | 0.00661 |
| `hmm__sm_vol3_1h_surprise` | 5/5 | 44 | 16 | 0.00615 |
| `hmm__hl_ret2_1h_entropy` | 5/5 | 43 | 15 | 0.00439 |
| `hmm__hl_trend3_1h_p1` | 5/5 | 43 | 10 | 0.01878 |
| `hmm__hl_rv3_4h_surprise` | 5/5 | 42 | 9 | 0.00916 |
| `hmm__hl_rv3_1h_entropy` | 5/5 | 40 | 17 | 0.00286 |
| `hmm__hl_rv4_1h_p0` | 5/5 | 40 | 12 | 0.00583 |
| `hmm__hl_rv3_1h_p2` | 5/5 | 38 | 11 | 0.00334 |
| `hmm__hl_rv4_1h_p3` | 5/5 | 38 | 10 | 0.00556 |
| `hmm__mtf_volagree_1h1d` | 5/5 | 38 | 10 | 0.00490 |
| `hmm__mtf_volagree_1h4h` | 5/5 | 37 | 12 | 0.00443 |
| `hmm__hl_rv4_1h_surprise` | 5/5 | 36 | 10 | 0.00400 |
| `hmm__hl_vol2_4h_surprise` | 5/5 | 36 | 11 | 0.00984 |
| `hmm__hl_rv3_1d_state` | 5/5 | 35 | 10 | 0.00107 |
| `hmm__hl_rv3_4h_p1` | 5/5 | 34 | 12 | 0.00573 |
| `hmm__hl_rv3_4h_state` | 5/5 | 34 | 9 | 0.00077 |
| `hmm__hl_rv4_1h_p1` | 5/5 | 33 | 10 | 0.00503 |
| `hmm__hl_rv4_1h_p2` | 5/5 | 32 | 11 | 0.00394 |
| `hmm__mtf_rvstate_1h4h` | 5/5 | 28 | 9 | 0.00121 |
| `hmm__mtf_voldiff_1h4h` | 5/5 | 16 | 4 | 0.00406 |
| `hmm__hl_vol2_4h_phigh` | 4/5 | 47 | 15 | 0.00871 |
| `hmm__hl_vol3_1h_p1` | 4/5 | 37 | 18 | 0.01698 |
| `hmm__hl_vol3_1h_surprise` | 4/5 | 37 | 12 | 0.00486 |
| `hmm__hl_rv2_1h_surprise` | 4/5 | 36 | 10 | 0.00389 |
| `hmm__hl_rv3_1h_p1` | 4/5 | 32 | 13 | 0.00272 |
| `hmm__hl_rv3_1h_surprise` | 4/5 | 29 | 11 | 0.00465 |
| `hmm__sm_ret2_1h_surprise` | 3/5 | 33 | 16 | 0.00987 |
| `hmm__hl_trend3_1h_p0` | 3/5 | 31 | 13 | 0.01361 |
| `hmm__hl_trend3_1h_surprise` | 3/5 | 29 | 12 | 0.00837 |
| `hmm__hl_rv3_1h_p0` | 3/5 | 20 | 8 | 0.00268 |
| `hmm__sm_vol2_1h_phigh` | 3/5 | 18 | 8 | 0.00682 |
| `hmm__sm_vol2_1h_surprise` | 2/5 | 20 | 10 | 0.00621 |
| `hmm__hl_ret2_1h_phigh` | 2/5 | 18 | 11 | 0.00998 |
| `hmm__hl_vol2_1h_surprise` | 2/5 | 15 | 10 | 0.00778 |
| `hmm__hl_rv3_1h_expvol` | 2/5 | 12 | 6 | 0.00476 |
| `hmm__hl_vol2_1d_phigh` | 1/5 | 8 | 8 | 0.00681 |
| `hmm__sm_ret2_1h_phigh` | 1/5 | 6 | 6 | 0.00658 |
| `hmm__hl_vol2_1h_phigh` | 0/5 | 0 | 0 | — |
| `hmm__hl_vol3_1h_p2` | 0/5 | 0 | 0 | — |
| `hmm__hl_rv2_1h_expret` | 0/5 | 0 | 0 | — |
| `hmm__hl_rv2_1h_expvol` | 0/5 | 0 | 0 | — |
| `hmm__hl_rv3_1h_expret` | 0/5 | 0 | 0 | — |

## Per-pair топ-3 фичи (по числу таргетов в final)

- **BTC/USDT:USDT**: `hmm__hl_rv3_1h_entropy`(17), `hmm__hl_vol3_1h_p0`(16), `hmm__hl_rv3_1d_p1`(16)
- **ETH/USDT:USDT**: `hmm__hl_rv3_1d_p2`(19), `hmm__hl_vol2_1d_surprise`(19), `hmm__hl_vol3_1h_p1`(18)
- **SOL/USDT:USDT**: `hmm__hl_ret2_1h_entropy`(15), `hmm__hl_rv2_1h_phigh`(14), `hmm__sm_vol3_1h_phigh`(14)
- **BAND/USDT:USDT**: `hmm__hl_rv2_1h_phigh`(18), `hmm__sm_ret2_1h_surprise`(16), `hmm__hl_rv3_1d_p0`(16)
- **ZEC/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(14), `hmm__hl_trend2_1h_dwell`(13), `hmm__hl_trend3_1h_p0`(13)