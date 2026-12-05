# Target Lab Report: DOT_ema50_36h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.038 | 1.5/2.5 | |
| default | Win Rate | 97.88% | 0.50/0.55 | |
| default | IC | 0.1588 | 0.02/0.04 | |
| default | Stability σ | 7.937 | 1.5/1.0 | |
| default | Tradability | 31.75% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.038 vs 1.5/2.5 → ✅
- Win Rate: 0.979 vs 0.5/0.55 → ✅
- IC: 0.159 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.937 vs 1.5/1.0 → ❌
- Tradability: 0.317 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json