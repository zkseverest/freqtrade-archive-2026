# Target Lab Report: HBAR_ema20_16h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 62.616 | 1.5/2.5 | |
| default | Win Rate | 97.13% | 0.50/0.55 | |
| default | IC | 0.1870 | 0.02/0.04 | |
| default | Stability σ | 1.597 | 1.5/1.0 | |
| default | Tradability | 2035.35% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 62.616 vs 1.5/2.5 → ✅
- Win Rate: 0.971 vs 0.5/0.55 → ✅
- IC: 0.187 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.597 vs 1.5/1.0 → ❌
- Tradability: 20.353 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json