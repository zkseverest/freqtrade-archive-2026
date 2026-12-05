# Target Lab Report: IOTA_sma100_8h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 32.044 | 1.5/2.5 | |
| default | Win Rate | 69.19% | 0.50/0.55 | |
| default | IC | 0.8090 | 0.02/0.04 | |
| default | Stability σ | 19.271 | 1.5/1.0 | |
| default | Tradability | 108.72% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 32.044 vs 1.5/2.5 → ✅
- Win Rate: 0.692 vs 0.5/0.55 → ✅
- IC: 0.809 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.271 vs 1.5/1.0 → ❌
- Tradability: 1.087 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json