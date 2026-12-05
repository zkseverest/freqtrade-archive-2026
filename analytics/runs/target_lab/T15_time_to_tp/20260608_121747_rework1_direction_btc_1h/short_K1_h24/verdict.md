# Target Lab Report: time_to_tp_direction_btc_1h_short_K1_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 10.000 | 1.5/2.5 | |
| default | Win Rate | 57.22% | 0.50/0.55 | |
| default | IC | 0.0597 | 0.02/0.04 | |
| default | Stability σ | 6.319 | 1.5/1.0 | |
| default | Tradability | 34061.08% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 10.000 vs 1.5/2.5 → ✅
- Win Rate: 0.572 vs 0.5/0.55 → ✅
- IC: 0.060 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.319 vs 1.5/1.0 → ❌
- Tradability: 340.611 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json