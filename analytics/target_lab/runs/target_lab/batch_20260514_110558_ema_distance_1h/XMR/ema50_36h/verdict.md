# Target Lab Report: XMR_ema50_36h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.386 | 1.5/2.5 | |
| default | Win Rate | 96.69% | 0.50/0.55 | |
| default | IC | 0.1641 | 0.02/0.04 | |
| default | Stability σ | 4.192 | 1.5/1.0 | |
| default | Tradability | 28.17% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.386 vs 1.5/2.5 → ✅
- Win Rate: 0.967 vs 0.5/0.55 → ✅
- IC: 0.164 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.192 vs 1.5/1.0 → ❌
- Tradability: 0.282 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json