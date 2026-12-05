# Target Lab Report: DASH_ema100_8h

**Pair:** DASH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 28.444 | 1.5/2.5 | |
| default | Win Rate | 71.08% | 0.50/0.55 | |
| default | IC | 0.8299 | 0.02/0.04 | |
| default | Stability σ | 10.580 | 1.5/1.0 | |
| default | Tradability | 95.91% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 28.444 vs 1.5/2.5 → ✅
- Win Rate: 0.711 vs 0.5/0.55 → ✅
- IC: 0.830 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.580 vs 1.5/1.0 → ❌
- Tradability: 0.959 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json