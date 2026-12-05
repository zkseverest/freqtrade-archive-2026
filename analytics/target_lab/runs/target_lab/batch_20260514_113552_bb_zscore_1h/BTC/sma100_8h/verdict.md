# Target Lab Report: BTC_sma100_8h

**Pair:** BTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.029 | 1.5/2.5 | |
| default | Win Rate | 66.90% | 0.50/0.55 | |
| default | IC | 0.7925 | 0.02/0.04 | |
| default | Stability σ | 0.822 | 1.5/1.0 | |
| default | Tradability | 107.22% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.029 vs 1.5/2.5 → ✅
- Win Rate: 0.669 vs 0.5/0.55 → ✅
- IC: 0.793 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.822 vs 1.5/1.0 → ✅
- Tradability: 1.072 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json