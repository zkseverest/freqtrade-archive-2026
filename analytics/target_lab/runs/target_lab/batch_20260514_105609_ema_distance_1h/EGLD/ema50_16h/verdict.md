# Target Lab Report: EGLD_ema50_16h

**Pair:** EGLD  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.568 | 1.5/2.5 | |
| default | Win Rate | 92.19% | 0.50/0.55 | |
| default | IC | 0.4654 | 0.02/0.04 | |
| default | Stability σ | 7.204 | 1.5/1.0 | |
| default | Tradability | 3606.15% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.568 vs 1.5/2.5 → ✅
- Win Rate: 0.922 vs 0.5/0.55 → ✅
- IC: 0.465 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.204 vs 1.5/1.0 → ❌
- Tradability: 36.061 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json