# Target Lab Report: HBAR_sma50_8h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.072 | 1.5/2.5 | |
| default | Win Rate | 78.93% | 0.50/0.55 | |
| default | IC | 0.6654 | 0.02/0.04 | |
| default | Stability σ | 5.239 | 1.5/1.0 | |
| default | Tradability | 82.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.072 vs 1.5/2.5 → ✅
- Win Rate: 0.789 vs 0.5/0.55 → ✅
- IC: 0.665 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.239 vs 1.5/1.0 → ❌
- Tradability: 0.824 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json