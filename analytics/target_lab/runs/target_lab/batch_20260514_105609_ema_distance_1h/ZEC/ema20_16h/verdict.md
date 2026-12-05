# Target Lab Report: ZEC_ema20_16h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.057 | 1.5/2.5 | |
| default | Win Rate | 96.89% | 0.50/0.55 | |
| default | IC | 0.2222 | 0.02/0.04 | |
| default | Stability σ | 2.201 | 1.5/1.0 | |
| default | Tradability | 1517.69% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.057 vs 1.5/2.5 → ✅
- Win Rate: 0.969 vs 0.5/0.55 → ✅
- IC: 0.222 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.201 vs 1.5/1.0 → ❌
- Tradability: 15.177 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json