# Target Lab Report: FIL_ema100_8h_a70

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 28.059 | 1.5/2.5 | |
| default | Win Rate | 65.99% | 0.50/0.55 | |
| default | IC | 0.8177 | 0.02/0.04 | |
| default | Stability σ | 29.157 | 1.5/1.0 | |
| default | Tradability | 57.69% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 28.059 vs 1.5/2.5 → ✅
- Win Rate: 0.660 vs 0.5/0.55 → ✅
- IC: 0.818 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 29.157 vs 1.5/1.0 → ❌
- Tradability: 0.577 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json