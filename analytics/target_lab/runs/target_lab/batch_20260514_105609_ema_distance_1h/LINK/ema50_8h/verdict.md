# Target Lab Report: LINK_ema50_8h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.664 | 1.5/2.5 | |
| default | Win Rate | 81.88% | 0.50/0.55 | |
| default | IC | 0.6762 | 0.02/0.04 | |
| default | Stability σ | 12.035 | 1.5/1.0 | |
| default | Tradability | 5128.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.664 vs 1.5/2.5 → ✅
- Win Rate: 0.819 vs 0.5/0.55 → ✅
- IC: 0.676 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 12.035 vs 1.5/1.0 → ❌
- Tradability: 51.280 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json