# Target Lab Report: ARPA_ema100_8h_a70

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.318 | 1.5/2.5 | |
| default | Win Rate | 66.06% | 0.50/0.55 | |
| default | IC | 0.7913 | 0.02/0.04 | |
| default | Stability σ | 63.200 | 1.5/1.0 | |
| default | Tradability | 56.25% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.318 vs 1.5/2.5 → ✅
- Win Rate: 0.661 vs 0.5/0.55 → ✅
- IC: 0.791 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 63.200 vs 1.5/1.0 → ❌
- Tradability: 0.563 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json