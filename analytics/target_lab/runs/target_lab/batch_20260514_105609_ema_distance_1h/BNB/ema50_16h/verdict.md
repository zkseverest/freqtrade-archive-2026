# Target Lab Report: BNB_ema50_16h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.962 | 1.5/2.5 | |
| default | Win Rate | 93.84% | 0.50/0.55 | |
| default | IC | 0.4646 | 0.02/0.04 | |
| default | Stability σ | 4.145 | 1.5/1.0 | |
| default | Tradability | 5842.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.962 vs 1.5/2.5 → ✅
- Win Rate: 0.938 vs 0.5/0.55 → ✅
- IC: 0.465 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.145 vs 1.5/1.0 → ❌
- Tradability: 58.424 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json