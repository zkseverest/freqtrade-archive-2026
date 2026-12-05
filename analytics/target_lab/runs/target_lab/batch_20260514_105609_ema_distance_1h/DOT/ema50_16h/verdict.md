# Target Lab Report: DOT_ema50_16h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.669 | 1.5/2.5 | |
| default | Win Rate | 92.66% | 0.50/0.55 | |
| default | IC | 0.4755 | 0.02/0.04 | |
| default | Stability σ | 7.531 | 1.5/1.0 | |
| default | Tradability | 3772.85% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.669 vs 1.5/2.5 → ✅
- Win Rate: 0.927 vs 0.5/0.55 → ✅
- IC: 0.475 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.531 vs 1.5/1.0 → ❌
- Tradability: 37.728 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json