# Target Lab Report: ENJ_ema100_8h

**Pair:** ENJ  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.317 | 1.5/2.5 | |
| default | Win Rate | 71.02% | 0.50/0.55 | |
| default | IC | 0.7975 | 0.02/0.04 | |
| default | Stability σ | 28.087 | 1.5/1.0 | |
| default | Tradability | 96.60% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.317 vs 1.5/2.5 → ✅
- Win Rate: 0.710 vs 0.5/0.55 → ✅
- IC: 0.797 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 28.087 vs 1.5/1.0 → ❌
- Tradability: 0.966 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json