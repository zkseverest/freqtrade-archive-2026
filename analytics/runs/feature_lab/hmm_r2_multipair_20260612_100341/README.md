# HMM campaign run [r2_multipair] 20260612_100341

- Pairs (36): ['1000SHIB/USDT:USDT', '1INCH/USDT:USDT', 'AAVE/USDT:USDT', 'ADA/USDT:USDT', 'ARPA/USDT:USDT', 'ATOM/USDT:USDT', 'AVAX/USDT:USDT', 'BAND/USDT:USDT', 'BCH/USDT:USDT', 'BNB/USDT:USDT', 'BTC/USDT:USDT', 'DASH/USDT:USDT', 'DOGE/USDT:USDT', 'DOT/USDT:USDT', 'EGLD/USDT:USDT', 'ENJ/USDT:USDT', 'ETH/USDT:USDT', 'FIL/USDT:USDT', 'HBAR/USDT:USDT', 'IOTA/USDT:USDT', 'LINK/USDT:USDT', 'LTC/USDT:USDT', 'NEAR/USDT:USDT', 'OP/USDT:USDT', 'POL/USDT:USDT', 'QTUM/USDT:USDT', 'SOL/USDT:USDT', 'SUI/USDT:USDT', 'SUSHI/USDT:USDT', 'TAO/USDT:USDT', 'TON/USDT:USDT', 'TRX/USDT:USDT', 'XLM/USDT:USDT', 'XMR/USDT:USDT', 'XRP/USDT:USDT', 'ZEC/USDT:USDT']
- Targets (8): ['regime_persistence', 'atr_hit_21', 'dual_barrier', 'forward_sortino', 'log_return', 'ema_slope_angle', 'ppr_native_structural', 'time_to_tp']
- Masks: ['always_on', 'ppr_any'] | Horizon: 24 | Features: 22
- SEL_CFG: {'max_nan_ratio': 0.3, 'corr_threshold': 0.95, 'mi_top_n': 40, 'perm_repeats': 2, 'perm_splits': 2, 'perm_min_samples': 250, 'final_top_n': 30, 'compute_vif': False, 'vif_filter': False}

⚠️ **C1 — global fit, lookahead LEAK.** Скрининг отвечает «есть ли сигнал», НЕ «готовы ли к live». Решение о выживших и causal C2 — отдельный шаг.