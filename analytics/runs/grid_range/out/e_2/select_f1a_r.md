# Блок F цикла 3 — отбор под голову на пуле п. 3 (f1a; pool2 без общерыночных mk__* 8: mk__br_dn24, mk__br_dn24_3atr, mk__btc_atr_pct, mk__btc_ret24_atr, mk__eth_ret24_atr, mk__ret24_mean, mk__ret24_disp, mk__corr_spike; mk__corr72 оставлен; пул 287 признаков; отбор 2022–2024, hold-out 2025; модель ботов XGBoost)

| голова | набор | признаков | IC 2025 обе / лонг / шорт | пол обе / лонг / шорт | в наборе: ix пары / ga / g_pos / mk__corr72 |
|---|---|---:|---|---|---|
| cont_p50 | R10 | 10 | 0.228 / 0.257 / 0.180 | 0.023 / 0.064 / -0.024 | 0 / 0 / 1 / 1 |
| cont_p50 | R15 | 15 | 0.249 / 0.266 / 0.220 | 0.034 / 0.059 / 0.051 | 0 / 1 / 1 / 1 |
| cont_p50 | R25 | 22 | 0.239 / 0.263 / 0.202 | 0.051 / 0.037 / 0.068 | 1 / 1 / 1 / 1 |
| cont_p50 | R15nv | 15 | 0.260 / 0.273 / 0.243 | 0.025 / 0.027 / 0.026 | 0 / 0 / 1 / 1 |
| cont_p50 | R15_noga | 15 | 0.239 / 0.263 / 0.203 | -0.001 / -0.011 / 0.011 | 2 / 0 / 1 / 1 |
| cont_p50 | R15x | 15 | 0.253 / 0.262 / 0.238 | 0.091 / 0.113 / 0.084 | 0 / 0 / 1 / 0 |
|  | топ-15 (VIF): grid_geometry__g_pos mk__corr72 htf__4h_pos20 time__hours_to_friday_8utc mr_geometry__htf_slope time__dom_sin changepoint__cusum_h12_bars_since trend__dmn_28 grid_geometry__va_pos trend__dmp_28 changepoint__cusum_x_hurst htf__4h_atr_pct time__is_sunday regime_ext__tscan_t_24 ga_f1a_va_w | | | | |
|  | FI по парам (30 пар, «в топ-5 у N пар»): grid_geometry__g_pos 20, htf__4h_pos20 15, mr_geometry__htf_slope 14, grid_geometry__va_pos 12, changepoint__cusum_h12_bars_since 11, changepoint__cusum_x_hurst 10 | | | | |
| cont_p80 | R10 | 10 | 0.124 / 0.131 / 0.079 | 0.070 / 0.088 / 0.030 | 1 / 0 / 0 / 0 |
| cont_p80 | R15 | 15 | 0.153 / 0.162 / 0.108 | 0.088 / 0.071 / 0.091 | 1 / 0 / 0 / 1 |
| cont_p80 | R25 | 24 | 0.124 / 0.133 / 0.068 | 0.104 / 0.128 / 0.061 | 1 / 1 / 0 / 1 |
| cont_p80 | R15nv | 15 | 0.119 / 0.127 / 0.066 | 0.046 / 0.042 / 0.024 | 1 / 0 / 0 / 1 |
| cont_p80 | R15_noga | 15 | 0.130 / 0.146 / 0.076 | 0.077 / 0.112 / 0.015 | 1 / 0 / 0 / 1 |
| cont_p80 | R15x | 15 | 0.057 / 0.104 / -0.034 | 0.025 / 0.054 / -0.021 | 1 / 1 / 0 / 0 |
|  | топ-15 (VIF): time__hours_to_friday_8utc grid_geometry__dist_poc_atr volatility__realized_vol_60 ix_corr_100 grid_geometry__reentry_up_age mr_geometry__htf_slope grid_geometry__adx14 changepoint__cusum_h6_rate grid_geometry__lower_wick_frac htf__1d_atr_pct htf__1d_pos20 htf__4h_ret1_atr mk__corr72 regime_ext__tscan_t_24 time__month_sin | | | | |
|  | FI по парам (30 пар, «в топ-5 у N пар»): mk__corr72 18, volatility__realized_vol_60 16, mr_geometry__htf_slope 15, grid_geometry__adx14 15, changepoint__cusum_h6_rate 13, time__hours_to_friday_8utc 11 | | | | |
| extw12 | R10 | 10 | 0.218 / 0.194 / 0.255 | 0.023 / -0.040 / 0.112 | 0 / 0 / 0 / 1 |
| extw12 | R15 | 15 | 0.211 / 0.175 / 0.272 | 0.007 / -0.043 / 0.134 | 0 / 0 / 0 / 1 |
| extw12 | R25 | 22 | 0.198 / 0.163 / 0.256 | -0.016 / -0.034 / 0.073 | 0 / 0 / 0 / 1 |
| extw12 | R15nv | 15 | 0.235 / 0.219 / 0.269 | 0.020 / 0.015 / 0.091 | 0 / 0 / 0 / 1 |
| extw12 | R15_noga | 15 | 0.195 / 0.150 / 0.269 | -0.004 / -0.062 / 0.069 | 0 / 0 / 0 / 1 |
| extw12 | R15x | 15 | 0.213 / 0.169 / 0.273 | 0.010 / 0.010 / 0.046 | 1 / 0 / 0 / 0 |
|  | топ-15 (VIF): grid_geometry__quiet mk__corr72 time__hours_to_friday_8utc grid_geometry__body_atr time__hour_cos grid_geometry__vol_ratio20 volatility__atr_ratio_50 momentum__willr_14 trend__dmp_28 regime_ext__autocorr_3_72 grid_geometry__vol_rank_365 htf__4h_rsi14 changepoint__cusum_h3_net changepoint__cusum_h12_ratio momentum__cci_28 | | | | |
|  | FI по парам (30 пар, «в топ-5 у N пар»): grid_geometry__quiet 26, grid_geometry__body_atr 17, mk__corr72 14, trend__dmp_28 14, momentum__cci_28 11, momentum__willr_14 10 | | | | |

## Абляция «с / без mk__*» (набор 15 с VIF-отсевом; IC hold-out 2025 обе / лонг / шорт)

| голова | Q15 цикла 2 (все mk__*) | рыночных mk__* в Q15 | R15 (без общерыночных, mk__corr72 есть) | R15x (без mk__corr72) |
|---|---|---:|---|---|
| cont_p50 | 0.211 / 0.238 / 0.170 | 5 | 0.249 / 0.266 / 0.220 | 0.253 / 0.262 / 0.238 |
| cont_p80 | 0.080 / 0.146 / -0.043 | 4 | 0.153 / 0.162 / 0.108 | 0.057 / 0.104 / -0.034 |
| extw12 | 0.213 / 0.206 / 0.250 | 5 | 0.211 / 0.175 / 0.272 | 0.213 / 0.169 / 0.273 |
