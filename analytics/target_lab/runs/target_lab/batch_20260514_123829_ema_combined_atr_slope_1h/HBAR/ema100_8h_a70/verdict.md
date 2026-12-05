# Target Lab Report: HBAR_ema100_8h_a70

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.769 | 1.5/2.5 | |
| default | Win Rate | 67.29% | 0.50/0.55 | |
| default | IC | 0.8283 | 0.02/0.04 | |
| default | Stability σ | 7.409 | 1.5/1.0 | |
| default | Tradability | 58.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.769 vs 1.5/2.5 → ✅
- Win Rate: 0.673 vs 0.5/0.55 → ✅
- IC: 0.828 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.409 vs 1.5/1.0 → ❌
- Tradability: 0.590 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json