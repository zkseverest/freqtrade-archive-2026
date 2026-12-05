# Target Lab Report: OP_ema50_8h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.688 | 1.5/2.5 | |
| default | Win Rate | 81.69% | 0.50/0.55 | |
| default | IC | 0.7064 | 0.02/0.04 | |
| default | Stability σ | 32.027 | 1.5/1.0 | |
| default | Tradability | 69.85% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.688 vs 1.5/2.5 → ✅
- Win Rate: 0.817 vs 0.5/0.55 → ✅
- IC: 0.706 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.027 vs 1.5/1.0 → ❌
- Tradability: 0.698 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json