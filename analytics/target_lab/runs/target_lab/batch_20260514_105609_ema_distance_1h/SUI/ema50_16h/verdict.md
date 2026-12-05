# Target Lab Report: SUI_ema50_16h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.044 | 1.5/2.5 | |
| default | Win Rate | 92.21% | 0.50/0.55 | |
| default | IC | 0.4707 | 0.02/0.04 | |
| default | Stability σ | 4.573 | 1.5/1.0 | |
| default | Tradability | 3179.09% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.044 vs 1.5/2.5 → ✅
- Win Rate: 0.922 vs 0.5/0.55 → ✅
- IC: 0.471 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.573 vs 1.5/1.0 → ❌
- Tradability: 31.791 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json