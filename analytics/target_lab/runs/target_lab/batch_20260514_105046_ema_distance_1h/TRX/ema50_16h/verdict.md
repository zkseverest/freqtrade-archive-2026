# Target Lab Report: TRX_ema50_16h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.929 | 1.5/2.5 | |
| default | Win Rate | 91.89% | 0.50/0.55 | |
| default | IC | 0.4426 | 0.02/0.04 | |
| default | Stability σ | 4.606 | 1.5/1.0 | |
| default | Tradability | 46.79% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.929 vs 1.5/2.5 → ✅
- Win Rate: 0.919 vs 0.5/0.55 → ✅
- IC: 0.443 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.606 vs 1.5/1.0 → ❌
- Tradability: 0.468 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json