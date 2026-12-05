# Target Lab Report: BNB_ema20_16h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.829 | 1.5/2.5 | |
| default | Win Rate | 97.06% | 0.50/0.55 | |
| default | IC | 0.1574 | 0.02/0.04 | |
| default | Stability σ | 4.929 | 1.5/1.0 | |
| default | Tradability | 3687.53% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.829 vs 1.5/2.5 → ✅
- Win Rate: 0.971 vs 0.5/0.55 → ✅
- IC: 0.157 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.929 vs 1.5/1.0 → ❌
- Tradability: 36.875 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json