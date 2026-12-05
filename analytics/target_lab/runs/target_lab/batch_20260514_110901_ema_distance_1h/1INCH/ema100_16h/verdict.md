# Target Lab Report: 1INCH_ema100_16h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.908 | 1.5/2.5 | |
| default | Win Rate | 81.22% | 0.50/0.55 | |
| default | IC | 0.6439 | 0.02/0.04 | |
| default | Stability σ | 3.870 | 1.5/1.0 | |
| default | Tradability | 66.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.908 vs 1.5/2.5 → ✅
- Win Rate: 0.812 vs 0.5/0.55 → ✅
- IC: 0.644 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.870 vs 1.5/1.0 → ❌
- Tradability: 0.670 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json