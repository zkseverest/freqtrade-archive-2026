# Target Lab Report: 1INCH_ema50_36h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 58.767 | 1.5/2.5 | |
| default | Win Rate | 98.30% | 0.50/0.55 | |
| default | IC | 0.1667 | 0.02/0.04 | |
| default | Stability σ | 5.877 | 1.5/1.0 | |
| default | Tradability | 30.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 58.767 vs 1.5/2.5 → ✅
- Win Rate: 0.983 vs 0.5/0.55 → ✅
- IC: 0.167 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.877 vs 1.5/1.0 → ❌
- Tradability: 0.304 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json