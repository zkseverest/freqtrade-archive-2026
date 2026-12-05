# Target Lab Report: TRX_ema200_8h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.606 | 1.5/2.5 | |
| default | Win Rate | 64.59% | 0.50/0.55 | |
| default | IC | 0.8783 | 0.02/0.04 | |
| default | Stability σ | 14.661 | 1.5/1.0 | |
| default | Tradability | 129.17% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.606 vs 1.5/2.5 → ✅
- Win Rate: 0.646 vs 0.5/0.55 → ✅
- IC: 0.878 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.661 vs 1.5/1.0 → ❌
- Tradability: 1.292 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json