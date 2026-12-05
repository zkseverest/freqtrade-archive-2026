# Target Lab Report: SUI_ema200_16h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.321 | 1.5/2.5 | |
| default | Win Rate | 72.29% | 0.50/0.55 | |
| default | IC | 0.7772 | 0.02/0.04 | |
| default | Stability σ | 5.384 | 1.5/1.0 | |
| default | Tradability | 91.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.321 vs 1.5/2.5 → ✅
- Win Rate: 0.723 vs 0.5/0.55 → ✅
- IC: 0.777 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.384 vs 1.5/1.0 → ❌
- Tradability: 0.914 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json