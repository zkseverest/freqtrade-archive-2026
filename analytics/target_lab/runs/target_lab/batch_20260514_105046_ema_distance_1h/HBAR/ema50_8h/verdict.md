# Target Lab Report: HBAR_ema50_8h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.075 | 1.5/2.5 | |
| default | Win Rate | 82.37% | 0.50/0.55 | |
| default | IC | 0.6843 | 0.02/0.04 | |
| default | Stability σ | 9.735 | 1.5/1.0 | |
| default | Tradability | 69.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.075 vs 1.5/2.5 → ✅
- Win Rate: 0.824 vs 0.5/0.55 → ✅
- IC: 0.684 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.735 vs 1.5/1.0 → ❌
- Tradability: 0.694 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json