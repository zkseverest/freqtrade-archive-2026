# Target Lab Report: SOL_ema20_16h

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.503 | 1.5/2.5 | |
| default | Win Rate | 96.66% | 0.50/0.55 | |
| default | IC | 0.1626 | 0.02/0.04 | |
| default | Stability σ | 2.838 | 1.5/1.0 | |
| default | Tradability | 29.18% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.503 vs 1.5/2.5 → ✅
- Win Rate: 0.967 vs 0.5/0.55 → ✅
- IC: 0.163 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.838 vs 1.5/1.0 → ❌
- Tradability: 0.292 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json