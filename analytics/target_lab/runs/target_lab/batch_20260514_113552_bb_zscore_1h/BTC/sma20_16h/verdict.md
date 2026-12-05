# Target Lab Report: BTC_sma20_16h

**Pair:** BTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 71.083 | 1.5/2.5 | |
| default | Win Rate | 94.69% | 0.50/0.55 | |
| default | IC | -0.0244 | 0.02/0.04 | |
| default | Stability σ | 2.544 | 1.5/1.0 | |
| default | Tradability | 33.13% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 71.083 vs 1.5/2.5 → ✅
- Win Rate: 0.947 vs 0.5/0.55 → ✅
- IC: 0.024 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 2.544 vs 1.5/1.0 → ❌
- Tradability: 0.331 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json