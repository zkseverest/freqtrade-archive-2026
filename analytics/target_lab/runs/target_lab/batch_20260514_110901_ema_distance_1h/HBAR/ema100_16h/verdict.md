# Target Lab Report: HBAR_ema100_16h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **MODEL_LAB**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.872 | 1.5/2.5 | |
| default | Win Rate | 83.72% | 0.50/0.55 | |
| default | IC | 0.6703 | 0.02/0.04 | |
| default | Stability σ | 0.684 | 1.5/1.0 | |
| default | Tradability | 68.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.872 vs 1.5/2.5 → ✅
- Win Rate: 0.837 vs 0.5/0.55 → ✅
- IC: 0.670 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 0.684 vs 1.5/1.0 → ✅
- Tradability: 0.686 vs 0.25/0.4 → ✅

## Next Steps
- Перейти к Feature Lab для построения признаков
- Обучить базовую модель LightGBMRegressorMultiTarget
- Провести walk-forward валидацию

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json