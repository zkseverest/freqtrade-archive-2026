# Target Lab Report: TRX_ema20_8h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.994 | 1.5/2.5 | |
| default | Win Rate | 95.69% | 0.50/0.55 | |
| default | IC | 0.4060 | 0.02/0.04 | |
| default | Stability σ | 2.863 | 1.5/1.0 | |
| default | Tradability | 8015.76% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.994 vs 1.5/2.5 → ✅
- Win Rate: 0.957 vs 0.5/0.55 → ✅
- IC: 0.406 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.863 vs 1.5/1.0 → ❌
- Tradability: 80.158 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json