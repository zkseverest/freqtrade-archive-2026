# Target Lab Report: HBAR_ema50_16h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.737 | 1.5/2.5 | |
| default | Win Rate | 92.81% | 0.50/0.55 | |
| default | IC | 0.4826 | 0.02/0.04 | |
| default | Stability σ | 0.970 | 1.5/1.0 | |
| default | Tradability | 3413.90% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.737 vs 1.5/2.5 → ✅
- Win Rate: 0.928 vs 0.5/0.55 → ✅
- IC: 0.483 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.970 vs 1.5/1.0 → ✅
- Tradability: 34.139 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json