# Target Lab Report: AVAX_ema50_8h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.310 | 1.5/2.5 | |
| default | Win Rate | 81.67% | 0.50/0.55 | |
| default | IC | 0.7104 | 0.02/0.04 | |
| default | Stability σ | 13.755 | 1.5/1.0 | |
| default | Tradability | 5399.99% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.310 vs 1.5/2.5 → ✅
- Win Rate: 0.817 vs 0.5/0.55 → ✅
- IC: 0.710 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.755 vs 1.5/1.0 → ❌
- Tradability: 54.000 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json