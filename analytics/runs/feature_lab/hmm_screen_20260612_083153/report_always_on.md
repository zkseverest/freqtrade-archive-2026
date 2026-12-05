# HMM screening — mask `always_on` (BTC/USDT 1h)

> ⚠️ **РЕЖИМ C1 — global fit, lookahead LEAK.** perm здесь = «есть ли сигнал», НЕ прод-готовность. Causal (C2) — отдельный шаг.

## Сводка по фичам (presence across targets)

`frequency` — в скольки таргетах фича попала в final (из 31). Медиана perm считается только по таргетам, где фича в final.

| Feature | freq | median_perm(when final) |
|---|---|---|
| `hmm__hl_regime3_surprise` | 30 | 0.01216 |
| `hmm__sm_volregime_p_high` | 26 | 0.06447 |
| `hmm__hl_entropy` | 26 | 0.03763 |
| `hmm__hl_surprise` | 26 | 0.01679 |
| `hmm__sm_volregime_surprise` | 26 | 0.01138 |
| `hmm__hl_regime3_p0` | 20 | 0.01587 |
| `hmm__hl_regime3_p1` | 18 | 0.01221 |
| `hmm__hl_volregime_p_high` | 16 | 0.03280 |
| `hmm__hl_volregime_dwell` | 15 | 0.01531 |
| `hmm__hl_regime3_exp_vol` | 12 | 0.06372 |
| `hmm__hl_volregime_surprise` | 12 | 0.02796 |
| `hmm__hl_regime3_p2` | 9 | 0.03934 |
| `hmm__hl_regime3_state` | 9 | 0.00097 |
| `hmm__hl_volregime_pswitch` | 0 | — |
| `hmm__hl_regime3_exp_ret` | 0 | — |
| `hmm__sm_surprise` | 0 | — |

## Perm по семействам таргетов (per-target, без усреднения)

### regime

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `regime_persistence` | 8711 | `hmm__hl_volregime_p_high` | 0.03670 | 11 |
| `sign_flip_rate` | 8760 | `hmm__hl_volregime_dwell` | 0.01331 | 8 |
| `extrema_smoothed` | 8774 | `hmm__hl_volregime_p_high` | 0.05263 | 10 |
| `multi_trajectory` | 8760 | `hmm__hl_entropy` | 0.12550 | 8 |
| `volume_regime_shift` | 8712 | `hmm__sm_volregime_p_high` | 0.87016 | 12 |

### volatility

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `atr_ratio` | 8737 | `hmm__hl_regime3_p1` | 1.14593 | 12 |
| `realized_vol_ratio` | 8737 | `hmm__hl_regime3_p1` | 1.21881 | 12 |
| `parkinson_natr` | 8737 | `hmm__hl_regime3_p1` | 1.47406 | 11 |
| `bb_width_change` | 8737 | `hmm__hl_regime3_p1` | 0.99235 | 13 |
| `bb_zscore` | 8760 | `hmm__hl_volregime_dwell` | 0.01531 | 5 |

### barrier

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `atr_hit_21` | 8746 | `hmm__hl_entropy` | 0.01776 | 5 |
| `dual_barrier` | 8760 | `hmm__hl_entropy` | 0.10051 | 7 |
| `dual_barrier_atr_norm` | 8747 | `hmm__hl_regime3_surprise` | 0.07795 | 9 |
| `triple_barrier` | 8746 | `hmm__hl_entropy` | 0.00468 | 4 |
| `trailing_stop_2rr` | 8746 | `hmm__sm_volregime_p_high` | 0.03941 | 9 |
| `excursion_atr` | 8747 | `hmm__sm_volregime_p_high` | 0.03826 | 9 |
| `time_to_tp` | 8746 | `hmm__sm_volregime_p_high` | 0.09396 | 8 |

### risk_return

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `forward_sharpe` | 8760 | `hmm__hl_entropy` | 0.01436 | 3 |
| `forward_sortino` | 8760 | `hmm__hl_regime3_surprise` | 0.04786 | 7 |
| `forward_efficiency` | 8760 | `hmm__sm_volregime_p_high` | 0.01868 | 6 |
| `abs_return` | 8747 | `hmm__sm_volregime_p_high` | 0.38190 | 11 |
| `abs_return_clipped` | 8747 | `hmm__sm_volregime_p_high` | 0.08153 | 8 |
| `abs_return_ema_ref` | 8747 | `hmm__sm_volregime_p_high` | 0.06884 | 7 |
| `log_return` | 8760 | `hmm__hl_entropy` | 0.11675 | 7 |
| `signed_abs_return` | 8747 | `hmm__sm_volregime_p_high` | 0.01488 | 2 |

### trend

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `ema_distance` | 8735 | `hmm__hl_regime3_surprise` | 0.05458 | 6 |
| `ema_distance_atr` | 8735 | `hmm__sm_volregime_p_high` | 0.06803 | 4 |
| `ema_slope_angle` | 8711 | `hmm__sm_volregime_p_high` | 0.13332 | 8 |
| `ema_combined_atr_slope` | 8711 | `hmm__hl_entropy` | 0.02031 | 3 |

### ppr_native

| Target | n_bars | top feature | top perm | #final |
|---|---|---|---|---|
| `ppr_native_adx` | 8759 | `hmm__sm_volregime_p_high` | 0.03841 | 11 |
| `ppr_native_structural` | 8759 | `hmm__hl_entropy` | 0.06280 | 9 |
