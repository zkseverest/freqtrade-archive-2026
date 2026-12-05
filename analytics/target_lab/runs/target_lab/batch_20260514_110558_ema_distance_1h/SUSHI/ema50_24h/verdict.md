# Target Lab Report: SUSHI_ema50_24h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 62.280 | 1.5/2.5 | |
| default | Win Rate | 95.96% | 0.50/0.55 | |
| default | IC | 0.2859 | 0.02/0.04 | |
| default | Stability σ | 4.735 | 1.5/1.0 | |
| default | Tradability | 37.91% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 62.280 vs 1.5/2.5 → ✅
- Win Rate: 0.960 vs 0.5/0.55 → ✅
- IC: 0.286 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.735 vs 1.5/1.0 → ❌
- Tradability: 0.379 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json