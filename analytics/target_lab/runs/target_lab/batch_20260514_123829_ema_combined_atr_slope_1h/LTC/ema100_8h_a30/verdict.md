# Target Lab Report: LTC_ema100_8h_a30

**Pair:** LTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.499 | 1.5/2.5 | |
| default | Win Rate | 65.12% | 0.50/0.55 | |
| default | IC | 0.8152 | 0.02/0.04 | |
| default | Stability σ | 17.892 | 1.5/1.0 | |
| default | Tradability | 58.49% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.499 vs 1.5/2.5 → ✅
- Win Rate: 0.651 vs 0.5/0.55 → ✅
- IC: 0.815 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 17.892 vs 1.5/1.0 → ❌
- Tradability: 0.585 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json