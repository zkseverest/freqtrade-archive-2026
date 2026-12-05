# Target Lab Report: BTC_ema100_8h

**Pair:** BTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.552 | 1.5/2.5 | |
| default | Win Rate | 70.11% | 0.50/0.55 | |
| default | IC | 0.8063 | 0.02/0.04 | |
| default | Stability σ | 0.693 | 1.5/1.0 | |
| default | Tradability | 94.28% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.552 vs 1.5/2.5 → ✅
- Win Rate: 0.701 vs 0.5/0.55 → ✅
- IC: 0.806 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.693 vs 1.5/1.0 → ✅
- Tradability: 0.943 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json