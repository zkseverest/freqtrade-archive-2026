# HMM campaign run [r1_discovery] 20260612_093451

- Pairs (5): ['BTC/USDT:USDT', 'ETH/USDT:USDT', 'SOL/USDT:USDT', 'BAND/USDT:USDT', 'ZEC/USDT:USDT']
- Targets (25): ['regime_persistence', 'sign_flip_rate', 'extrema_smoothed', 'multi_trajectory', 'atr_hit_21', 'dual_barrier', 'dual_barrier_atr_norm', 'triple_barrier', 'trailing_stop_2rr', 'excursion_atr', 'time_to_tp', 'forward_sharpe', 'forward_sortino', 'forward_efficiency', 'abs_return', 'abs_return_clipped', 'abs_return_ema_ref', 'log_return', 'signed_abs_return', 'ema_distance', 'ema_distance_atr', 'ema_slope_angle', 'ema_combined_atr_slope', 'ppr_native_adx', 'ppr_native_structural']
- Masks: ['always_on', 'ppr_any'] | Horizon: 24 | Features: 61
- SEL_CFG: {'max_nan_ratio': 0.3, 'corr_threshold': 0.95, 'mi_top_n': 40, 'perm_repeats': 2, 'perm_splits': 2, 'perm_min_samples': 250, 'final_top_n': 30, 'compute_vif': False, 'vif_filter': False}

⚠️ **C1 — global fit, lookahead LEAK.** Скрининг отвечает «есть ли сигнал», НЕ «готовы ли к live». Решение о выживших и causal C2 — отдельный шаг.