# Target Lab Report: HBAR_ema100_16h_a50

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.643 | 1.5/2.5 | |
| default | Win Rate | 75.23% | 0.50/0.55 | |
| default | IC | 0.7046 | 0.02/0.04 | |
| default | Stability σ | 2.001 | 1.5/1.0 | |
| default | Tradability | 60.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.643 vs 1.5/2.5 → ✅
- Win Rate: 0.752 vs 0.5/0.55 → ✅
- IC: 0.705 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.001 vs 1.5/1.0 → ❌
- Tradability: 0.606 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json