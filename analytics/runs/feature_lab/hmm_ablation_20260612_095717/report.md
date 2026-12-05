# HMM library ablation (Round 3)

> ⚠️ C1 (global fit, leak) — относительное сравнение наборов.

## Групповая абляция: HL vs SM vs BOTH (OOS R²)

`lift_both_vs_best` > 0 → вторая библиотека добавляет сигнал поверх лучшей.

| pair | target | R2_hl | R2_sm | R2_both | lift_both_vs_best |
|---|---|---|---|---|---|
| BTC/USDT:USDT | regime_persistence | -0.1175 | -0.0762 | -0.1062 | -0.0300 |
| BTC/USDT:USDT | atr_hit_21 | -0.1579 | -0.0717 | -0.1480 | -0.0763 |
| BTC/USDT:USDT | log_return | -0.3932 | -0.1461 | -0.3945 | -0.2485 |
| BTC/USDT:USDT | ppr_native_structural | -0.1111 | -0.0115 | -0.1048 | -0.0933 |
| ETH/USDT:USDT | regime_persistence | -0.1991 | -0.0622 | -0.1637 | -0.1015 |
| ETH/USDT:USDT | atr_hit_21 | -0.1579 | -0.0579 | -0.1542 | -0.0963 |
| ETH/USDT:USDT | log_return | -0.3493 | -0.0976 | -0.3273 | -0.2297 |
| ETH/USDT:USDT | ppr_native_structural | -0.1235 | 0.0355 | -0.1006 | -0.1361 |
| SOL/USDT:USDT | regime_persistence | -0.0425 | -0.0530 | -0.0271 | 0.0154 |
| SOL/USDT:USDT | atr_hit_21 | -0.1227 | -0.0241 | -0.1287 | -0.1047 |
| SOL/USDT:USDT | log_return | -0.2756 | -0.0942 | -0.2588 | -0.1645 |
| SOL/USDT:USDT | ppr_native_structural | -0.1020 | 0.0688 | -0.0952 | -0.1641 |

### Средний lift по всем (pair×target)

- mean lift_both_vs_best = **-0.1191**
- mean R2_hl = -0.1794 | mean R2_sm = -0.0492 | mean R2_both = -0.1674

## Matched-pair: vol-режим hl vs sm vs both (OOS R²)

| pair | target | R2_hl | R2_sm | R2_hl+sm |
|---|---|---|---|---|
| BTC/USDT:USDT | regime_persistence | -0.0719 | -0.0615 | -0.0750 |
| BTC/USDT:USDT | atr_hit_21 | -0.0609 | -0.0580 | -0.0789 |
| BTC/USDT:USDT | log_return | -0.1117 | -0.0970 | -0.1174 |
| BTC/USDT:USDT | ppr_native_structural | -0.0569 | -0.0448 | -0.0630 |
| ETH/USDT:USDT | regime_persistence | -0.0669 | -0.0595 | -0.0637 |
| ETH/USDT:USDT | atr_hit_21 | -0.0557 | -0.0447 | -0.0538 |
| ETH/USDT:USDT | log_return | -0.0909 | -0.0784 | -0.0943 |
| ETH/USDT:USDT | ppr_native_structural | -0.0631 | -0.0528 | -0.0693 |
| SOL/USDT:USDT | regime_persistence | -0.0488 | -0.0432 | -0.0529 |
| SOL/USDT:USDT | atr_hit_21 | -0.0594 | -0.0434 | -0.0633 |
| SOL/USDT:USDT | log_return | -0.0909 | -0.0818 | -0.0999 |
| SOL/USDT:USDT | ppr_native_structural | -0.0494 | -0.0378 | -0.0506 |