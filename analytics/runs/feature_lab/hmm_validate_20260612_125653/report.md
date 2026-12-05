# HMM validation: leak-fix + placebo (аудит P1/P2)

Baseline: ['momentum', 'trend', 'volatility', 'regime', 'returns', 'microstructure', 'divergence'] | HMM_TOP: 12 | placebo×6

| pair | target | R2_base | lift_legacy | lift_causal | placebo_mean | placebo_p95 |
|---|---|---|---|---|---|---|
| BTC/USDT:USDT | regime_persistence | +0.1333 | -0.0063 | +0.0031 | -0.0263 | +0.0046 |
| BTC/USDT:USDT | atr_hit_21 | -0.2230 | +0.0745 | +0.0355 | +0.0015 | +0.0318 |
| BTC/USDT:USDT | ppr_native_structural | +0.1030 | +0.0149 | +0.0136 | -0.0116 | +0.0053 |
| BTC/USDT:USDT | forward_sortino | -0.2034 | -0.0238 | -0.0581 | -0.0619 | +0.0201 |
| ETH/USDT:USDT | regime_persistence | -0.0574 | +0.0332 | -0.0360 | +0.0480 | +0.1191 |
| ETH/USDT:USDT | atr_hit_21 | -0.1991 | -0.0187 | -0.0364 | -0.0378 | +0.0037 |
| ETH/USDT:USDT | ppr_native_structural | +0.0846 | +0.0124 | -0.0113 | -0.0140 | -0.0062 |
| ETH/USDT:USDT | forward_sortino | -0.2550 | +0.0446 | -0.0565 | +0.0349 | +0.0631 |
| SOL/USDT:USDT | regime_persistence | +0.0610 | +0.0859 | +0.0957 | +0.0230 | +0.0450 |
| SOL/USDT:USDT | atr_hit_21 | -0.1389 | +0.0226 | +0.0070 | -0.0307 | -0.0118 |
| SOL/USDT:USDT | ppr_native_structural | +0.1412 | +0.0209 | +0.0181 | -0.0014 | +0.0093 |
| SOL/USDT:USDT | forward_sortino | -0.1130 | +0.0054 | -0.0487 | -0.1183 | -0.0374 |
| BAND/USDT:USDT | regime_persistence | +0.1238 | -0.0383 | -0.0171 | -0.0012 | +0.0413 |
| BAND/USDT:USDT | atr_hit_21 | -0.1711 | +0.0250 | +0.0010 | -0.0180 | +0.0025 |
| BAND/USDT:USDT | ppr_native_structural | +0.1229 | +0.0273 | +0.0139 | -0.0019 | +0.0068 |
| BAND/USDT:USDT | forward_sortino | -0.3050 | +0.0821 | -0.0804 | -0.0144 | +0.0735 |

## Сводка

- mean **lift_legacy = +0.0226** (с intraday-утечкой)
- mean **lift_causal = -0.0098** (утечка убрана, shift(1) на TF)
- mean **placebo = -0.0144** (нуль-распределение)
- lift_causal > placebo_p95 в **6/16** случаях

**Вердикт:** СИГНАЛ ПОД ВОПРОСОМ — был во многом утечкой (causal сохранил -43% от legacy-lift)