# Target Lab Report: time_to_tp_direction_btc_1h_long_K1_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -13.940 | 1.5/2.5 | |
| default | Win Rate | 41.96% | 0.50/0.55 | |
| default | IC | 0.0713 | 0.02/0.04 | |
| default | Stability σ | 6.840 | 1.5/1.0 | |
| default | Tradability | 34268.27% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -13.940 vs 1.5/2.5 → ❌
- Win Rate: 0.420 vs 0.5/0.55 → ❌
- IC: 0.071 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.840 vs 1.5/1.0 → ❌
- Tradability: 342.683 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json