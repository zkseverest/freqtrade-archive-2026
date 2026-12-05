# Target Lab Report: QTUM_ema200_8h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.549 | 1.5/2.5 | |
| default | Win Rate | 64.83% | 0.50/0.55 | |
| default | IC | 0.8719 | 0.02/0.04 | |
| default | Stability σ | 0.837 | 1.5/1.0 | |
| default | Tradability | 130.85% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.549 vs 1.5/2.5 → ✅
- Win Rate: 0.648 vs 0.5/0.55 → ✅
- IC: 0.872 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.837 vs 1.5/1.0 → ✅
- Tradability: 1.308 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json