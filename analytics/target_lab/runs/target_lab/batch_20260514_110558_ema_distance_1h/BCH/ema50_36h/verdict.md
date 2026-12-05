# Target Lab Report: BCH_ema50_36h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.286 | 1.5/2.5 | |
| default | Win Rate | 96.12% | 0.50/0.55 | |
| default | IC | 0.1833 | 0.02/0.04 | |
| default | Stability σ | 6.901 | 1.5/1.0 | |
| default | Tradability | 30.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.286 vs 1.5/2.5 → ✅
- Win Rate: 0.961 vs 0.5/0.55 → ✅
- IC: 0.183 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.901 vs 1.5/1.0 → ❌
- Tradability: 0.302 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json