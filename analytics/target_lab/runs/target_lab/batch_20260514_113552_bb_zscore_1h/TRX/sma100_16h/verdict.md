# Target Lab Report: TRX_sma100_16h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.848 | 1.5/2.5 | |
| default | Win Rate | 78.98% | 0.50/0.55 | |
| default | IC | 0.6351 | 0.02/0.04 | |
| default | Stability σ | 0.771 | 1.5/1.0 | |
| default | Tradability | 74.98% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.848 vs 1.5/2.5 → ✅
- Win Rate: 0.790 vs 0.5/0.55 → ✅
- IC: 0.635 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.771 vs 1.5/1.0 → ✅
- Tradability: 0.750 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json