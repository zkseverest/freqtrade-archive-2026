# HMM screening — mask `ppr_any` (BTC/USDT 1h)

> ⚠️ **РЕЖИМ C1 — global fit, lookahead LEAK.** perm здесь = «есть ли сигнал», НЕ прод-готовность. Causal (C2) — отдельный шаг.

## Сводка по фичам (presence across targets)

`frequency` — в скольки таргетах фича попала в final (из 31). Медиана perm считается только по таргетам, где фича в final.

| Feature | freq | median_perm(when final) |
|---|---|---|
| `hmm__sm_volregime_p_high` | 17 | 0.04678 |
| `hmm__hl_regime3_exp_vol` | 16 | 0.03135 |
| `hmm__hl_regime3_p0` | 15 | 0.02446 |
| `hmm__hl_regime3_surprise` | 14 | 0.02436 |
| `hmm__hl_regime3_p1` | 13 | 0.10996 |
| `hmm__hl_surprise` | 13 | 0.03434 |
| `hmm__hl_volregime_p_high` | 13 | 0.01738 |
| `hmm__sm_volregime_surprise` | 13 | 0.01435 |
| `hmm__hl_volregime_dwell` | 10 | 0.05455 |
| `hmm__hl_entropy` | 10 | 0.03478 |
| `hmm__hl_volregime_surprise` | 10 | 0.02253 |
| `hmm__hl_regime3_state` | 10 | 0.00156 |
| `hmm__hl_regime3_p2` | 9 | 0.01002 |
| `hmm__hl_volregime_pswitch` | 0 | — |
| `hmm__hl_regime3_exp_ret` | 0 | — |
| `hmm__sm_surprise` | 0 | — |

## Perm по семействам таргетов (per-target, без усреднения)

### regime

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `regime_persistence` | 575 | `hmm__hl_regime3_p0` | 0.03009 | 7 |
| `sign_flip_rate` | 576 | `hmm__hl_surprise` | 0.06251 | 7 |
| `extrema_smoothed` | 579 | `hmm__hl_volregime_dwell` | 0.03693 | 4 |
| `multi_trajectory` | 576 | `hmm__hl_volregime_surprise` | 0.03161 | 3 |
| `volume_regime_shift` | 575 | `hmm__hl_regime3_p1` | 0.17671 | 8 |

### volatility

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `atr_ratio` | 576 | `hmm__hl_regime3_p1` | 0.20097 | 9 |
| `realized_vol_ratio` | 576 | `hmm__hl_regime3_p1` | 0.14929 | 12 |
| `parkinson_natr` | 576 | `hmm__hl_regime3_p1` | 0.16335 | 11 |
| `bb_width_change` | 576 | `hmm__sm_volregime_p_high` | 0.28731 | 7 |
| `bb_zscore` | 576 | `hmm__hl_volregime_dwell` | 0.05710 | 2 |

### barrier

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `atr_hit_21` | 576 | `hmm__hl_entropy` | 0.02888 | 3 |
| `dual_barrier` | 576 | `hmm__hl_regime3_surprise` | 0.07813 | 6 |
| `dual_barrier_atr_norm` | 576 | `hmm__hl_regime3_p1` | 0.16152 | 10 |
| `triple_barrier` | 576 | `hmm__hl_entropy` | 0.02093 | 1 |
| `trailing_stop_2rr` | 576 | `hmm__sm_volregime_surprise` | 0.01435 | 1 |
| `excursion_atr` | 576 | `hmm__sm_volregime_p_high` | 0.05403 | 2 |
| `time_to_tp` | 576 | `hmm__hl_entropy` | 0.01939 | 1 |

### risk_return

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `forward_sharpe` | 576 | `hmm__hl_regime3_state` | -0.00114 | 0 |
| `forward_sortino` | 576 | `hmm__sm_volregime_p_high` | 0.04678 | 7 |
| `forward_efficiency` | 576 | `hmm__hl_surprise` | 0.03224 | 5 |
| `abs_return` | 576 | `hmm__hl_regime3_p1` | 0.33376 | 9 |
| `abs_return_clipped` | 576 | `hmm__hl_regime3_p1` | 0.10996 | 9 |
| `abs_return_ema_ref` | 576 | `hmm__hl_regime3_p0` | 0.03162 | 5 |
| `log_return` | 576 | `hmm__hl_volregime_surprise` | 0.03002 | 4 |
| `signed_abs_return` | 576 | `hmm__hl_volregime_dwell` | 0.06718 | 6 |

### trend

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `ema_distance` | 576 | `hmm__hl_regime3_p0` | 0.01971 | 1 |
| `ema_distance_atr` | 576 | `hmm__hl_regime3_exp_vol` | 0.05401 | 7 |
| `ema_slope_angle` | 575 | `hmm__hl_regime3_exp_vol` | 0.06607 | 5 |
| `ema_combined_atr_slope` | 575 | `hmm__sm_volregime_p_high` | 0.02365 | 1 |

### ppr_native

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `ppr_native_adx` | 576 | `hmm__hl_volregime_p_high` | 0.08824 | 8 |
| `ppr_native_structural` | 576 | `hmm__hl_volregime_p_high` | 0.05343 | 2 |
