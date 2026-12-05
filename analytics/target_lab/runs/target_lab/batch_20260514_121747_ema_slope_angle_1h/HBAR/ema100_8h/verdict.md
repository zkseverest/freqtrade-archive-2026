# Target Lab Report: HBAR_ema100_8h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 21.021 | 1.5/2.5 | |
| default | Win Rate | 62.00% | 0.50/0.55 | |
| default | IC | 0.8590 | 0.02/0.04 | |
| default | Stability σ | 11.151 | 1.5/1.0 | |
| default | Tradability | 58.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 21.021 vs 1.5/2.5 → ✅
- Win Rate: 0.620 vs 0.5/0.55 → ✅
- IC: 0.859 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.151 vs 1.5/1.0 → ❌
- Tradability: 0.590 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json