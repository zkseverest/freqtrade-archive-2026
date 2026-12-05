# Target Lab Report: ZEC_ema200_16h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.870 | 1.5/2.5 | |
| default | Win Rate | 73.45% | 0.50/0.55 | |
| default | IC | 0.8159 | 0.02/0.04 | |
| default | Stability σ | 2.615 | 1.5/1.0 | |
| default | Tradability | 100.09% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.870 vs 1.5/2.5 → ✅
- Win Rate: 0.735 vs 0.5/0.55 → ✅
- IC: 0.816 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.615 vs 1.5/1.0 → ❌
- Tradability: 1.001 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json