# Target Lab Report: ETH_ema100_8h_a50

**Pair:** ETH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.609 | 1.5/2.5 | |
| default | Win Rate | 63.81% | 0.50/0.55 | |
| default | IC | 0.8256 | 0.02/0.04 | |
| default | Stability σ | 24.050 | 1.5/1.0 | |
| default | Tradability | 56.01% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.609 vs 1.5/2.5 → ✅
- Win Rate: 0.638 vs 0.5/0.55 → ✅
- IC: 0.826 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 24.050 vs 1.5/1.0 → ❌
- Tradability: 0.560 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json