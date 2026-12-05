# Target Lab Report: TAO_ema50_36h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 68.053 | 1.5/2.5 | |
| default | Win Rate | 98.00% | 0.50/0.55 | |
| default | IC | 0.1785 | 0.02/0.04 | |
| default | Stability σ | 6.282 | 1.5/1.0 | |
| default | Tradability | 31.43% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 68.053 vs 1.5/2.5 → ✅
- Win Rate: 0.980 vs 0.5/0.55 → ✅
- IC: 0.178 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.282 vs 1.5/1.0 → ❌
- Tradability: 0.314 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json