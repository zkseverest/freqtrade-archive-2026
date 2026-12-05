# Target Lab Report: HBAR_ema20_16h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.209 | 1.5/2.5 | |
| default | Win Rate | 86.75% | 0.50/0.55 | |
| default | IC | 0.5313 | 0.02/0.04 | |
| default | Stability σ | 0.814 | 1.5/1.0 | |
| default | Tradability | 60.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.209 vs 1.5/2.5 → ✅
- Win Rate: 0.867 vs 0.5/0.55 → ✅
- IC: 0.531 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.814 vs 1.5/1.0 → ✅
- Tradability: 0.606 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json