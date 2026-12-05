# HMM incremental ablation (Round 5)

> ⚠️ HMM-фичи C1 (leak). lift > 0 → HMM добавляют прирост поверх baseline.

Baseline groups: ['momentum', 'trend', 'volatility', 'regime', 'returns', 'microstructure', 'divergence']

HMM top (12): ['hl_rv3_1d_p2', 'hl_rv3_1d_surprise', 'hl_vol2_1d_surprise', 'hl_rv3_4h_p0', 'hl_rv3_4h_surprise', 'sm_vol3_1h_phigh', 'hl_trend3_1h_p2', 'hl_trend2_1h_phigh', 'hl_vol2_1h_dwell', 'hl_vol2_1h_entropy', 'hl_ret3_1h_entropy', 'hl_rv2_1h_phigh']

| pair | target | R2_base | R2_base+hmm | lift |
|---|---|---|---|---|
| BTC/USDT:USDT | regime_persistence | +0.1333 | +0.1270 | -0.0063 |
| BTC/USDT:USDT | atr_hit_21 | -0.2230 | -0.1485 | +0.0745 |
| BTC/USDT:USDT | ppr_native_structural | +0.1030 | +0.1179 | +0.0149 |
| BTC/USDT:USDT | forward_sortino | -0.2034 | -0.2272 | -0.0238 |
| BTC/USDT:USDT | time_to_tp | -0.1209 | -0.1035 | +0.0175 |
| ETH/USDT:USDT | regime_persistence | -0.0574 | -0.0242 | +0.0332 |
| ETH/USDT:USDT | atr_hit_21 | -0.1991 | -0.2178 | -0.0187 |
| ETH/USDT:USDT | ppr_native_structural | +0.0846 | +0.0971 | +0.0124 |
| ETH/USDT:USDT | forward_sortino | -0.2550 | -0.2105 | +0.0446 |
| ETH/USDT:USDT | time_to_tp | -0.1813 | -0.1604 | +0.0209 |
| SOL/USDT:USDT | regime_persistence | +0.0610 | +0.1469 | +0.0859 |
| SOL/USDT:USDT | atr_hit_21 | -0.1389 | -0.1163 | +0.0226 |
| SOL/USDT:USDT | ppr_native_structural | +0.1412 | +0.1621 | +0.0209 |
| SOL/USDT:USDT | forward_sortino | -0.1130 | -0.1076 | +0.0054 |
| SOL/USDT:USDT | time_to_tp | -0.1217 | -0.1054 | +0.0162 |
| BAND/USDT:USDT | regime_persistence | +0.1238 | +0.0855 | -0.0383 |
| BAND/USDT:USDT | atr_hit_21 | -0.1711 | -0.1462 | +0.0250 |
| BAND/USDT:USDT | ppr_native_structural | +0.1229 | +0.1502 | +0.0273 |
| BAND/USDT:USDT | forward_sortino | -0.3050 | -0.2229 | +0.0821 |
| BAND/USDT:USDT | time_to_tp | -0.1464 | -0.1058 | +0.0405 |

**lift>0 в 16/20 случаях** | mean lift = **+0.0228** | median lift = +0.0209

По таргетам (mean lift):
- regime_persistence: +0.0186
- atr_hit_21: +0.0258
- ppr_native_structural: +0.0189
- forward_sortino: +0.0271
- time_to_tp: +0.0238