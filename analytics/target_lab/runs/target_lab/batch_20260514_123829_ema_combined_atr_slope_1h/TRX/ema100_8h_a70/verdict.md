# Target Lab Report: TRX_ema100_8h_a70

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 32.407 | 1.5/2.5 | |
| default | Win Rate | 66.28% | 0.50/0.55 | |
| default | IC | 0.8154 | 0.02/0.04 | |
| default | Stability σ | 17.785 | 1.5/1.0 | |
| default | Tradability | 62.72% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 32.407 vs 1.5/2.5 → ✅
- Win Rate: 0.663 vs 0.5/0.55 → ✅
- IC: 0.815 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 17.785 vs 1.5/1.0 → ❌
- Tradability: 0.627 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json