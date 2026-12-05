# Блок F цикла 2 — отбор под голову на пуле п. 2 (f1a; ix_* — только «пара против рынка» 8, без общерыночных ix_* и xr_*; пул 295 признаков; отбор 2022–2024, hold-out 2025; модель ботов XGBoost)

| голова | набор | признаков | IC 2025 обе / лонг / шорт | пол обе / лонг / шорт | новых в наборе (ix пары / ga / gk8) |
|---|---|---:|---|---|---|
| cont_p50 | Q10 | 10 | 0.224 / 0.251 / 0.182 | 0.022 / 0.098 / 0.007 | 1 / 0 / 0 |
| cont_p50 | Q15 | 15 | 0.211 / 0.238 / 0.170 | 0.001 / 0.037 / -0.021 | 1 / 0 / 0 |
| cont_p50 | Q25 | 24 | 0.237 / 0.259 / 0.204 | 0.014 / 0.032 / -0.013 | 1 / 0 / 0 |
| cont_p50 | Q15nv | 15 | 0.228 / 0.267 / 0.163 | 0.008 / 0.039 / -0.003 | 1 / 0 / 0 |
| cont_p50 | Q15_noga | 15 | 0.230 / 0.254 / 0.194 | 0.026 / 0.039 / 0.026 | 0 / 0 / 0 |
|  | топ-15 (VIF): grid_geometry__g_pos htf__4h_pos20 time__hours_to_friday_8utc mk__ret24_disp mr_geometry__htf_slope ix_rs_rank_24 trend__macd_hist regime_ext__tscan_t_24 changepoint__cusum_h12_bars_since mk__corr72 mk__eth_ret24_atr mk__corr_spike time__dow_cos htf__4h_atr_pct mk__btc_ret24_atr | | | | |
|  | FI по парам (30 пар, «в топ-5 у N пар»): htf__4h_pos20 19, mr_geometry__htf_slope 17, grid_geometry__g_pos 16, trend__macd_hist 14, changepoint__cusum_h12_bars_since 14, mk__corr_spike 13 | | | | |
| cont_p80 | Q10 | 10 | 0.037 / 0.071 / -0.046 | 0.036 / -0.018 / 0.112 | 1 / 1 / 0 |
| cont_p80 | Q15 | 15 | 0.080 / 0.146 / -0.043 | 0.063 / -0.004 / 0.149 | 1 / 2 / 0 |
| cont_p80 | Q25 | 25 | 0.114 / 0.169 / -0.004 | 0.022 / -0.017 / 0.093 | 1 / 2 / 0 |
| cont_p80 | Q15nv | 15 | 0.080 / 0.146 / -0.043 | 0.063 / -0.004 / 0.149 | 1 / 2 / 0 |
| cont_p80 | Q15_noga | 15 | 0.036 / 0.050 / -0.041 | -0.002 / -0.057 / 0.033 | 1 / 0 / 0 |
|  | топ-15 (VIF): time__hours_to_friday_8utc htf__4h_rsi14 grid_geometry__dist_poc_atr mk__btc_ret24_atr htf__1d_atr_pct mk__br_dn24 ix_corr_100 htf__1d_pos20 changepoint__cusum_h6_rate ga_gw8_va_w htf__1d_rsi14 ga_gw8_poc_drift mk__eth_ret24_atr volatility__realized_vol_60 mk__ret24_disp | | | | |
|  | FI по парам (30 пар, «в топ-5 у N пар»): ga_gw8_va_w 17, time__hours_to_friday_8utc 16, htf__4h_rsi14 12, grid_geometry__dist_poc_atr 11, volatility__realized_vol_60 11, mk__br_dn24 10 | | | | |
| extw12 | Q10 | 10 | 0.222 / 0.209 / 0.273 | 0.027 / 0.044 / 0.032 | 0 / 0 / 0 |
| extw12 | Q15 | 15 | 0.213 / 0.206 / 0.250 | -0.027 / -0.023 / 0.025 | 0 / 0 / 0 |
| extw12 | Q25 | 23 | 0.179 / 0.149 / 0.235 | 0.020 / 0.055 / -0.017 | 0 / 0 / 0 |
| extw12 | Q15nv | 15 | 0.230 / 0.221 / 0.274 | -0.036 / -0.030 / -0.008 | 0 / 0 / 0 |
| extw12 | Q15_noga | 15 | 0.202 / 0.160 / 0.273 | -0.014 / 0.007 / 0.004 | 0 / 0 / 0 |
|  | топ-15 (VIF): grid_geometry__quiet mk__corr72 time__hours_to_friday_8utc mk__btc_atr_pct mk__eth_ret24_atr momentum__willr_14 mk__ret24_disp mk__hour_sin trend__dmp_28 time__hour_cos trend__macd_signal grid_geometry__vol_rank_365 grid_geometry__body_atr mk__btc_ret24_atr htf__4h_rsi14 | | | | |
|  | FI по парам (30 пар, «в топ-5 у N пар»): grid_geometry__quiet 27, grid_geometry__body_atr 20, momentum__willr_14 17, trend__dmp_28 15, mk__eth_ret24_atr 14, mk__corr72 11 | | | | |
