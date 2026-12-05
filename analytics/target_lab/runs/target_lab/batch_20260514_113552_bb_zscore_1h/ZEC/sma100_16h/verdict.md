# Target Lab Report: ZEC_sma100_16h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.189 | 1.5/2.5 | |
| default | Win Rate | 80.08% | 0.50/0.55 | |
| default | IC | 0.6605 | 0.02/0.04 | |
| default | Stability σ | 1.142 | 1.5/1.0 | |
| default | Tradability | 80.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.189 vs 1.5/2.5 → ✅
- Win Rate: 0.801 vs 0.5/0.55 → ✅
- IC: 0.660 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.142 vs 1.5/1.0 → ⚠️
- Tradability: 0.807 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json