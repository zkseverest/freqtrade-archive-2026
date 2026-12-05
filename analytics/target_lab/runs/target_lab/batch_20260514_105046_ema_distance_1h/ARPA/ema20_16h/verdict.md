# Target Lab Report: ARPA_ema20_16h

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.384 | 1.5/2.5 | |
| default | Win Rate | 95.86% | 0.50/0.55 | |
| default | IC | 0.1429 | 0.02/0.04 | |
| default | Stability σ | 6.752 | 1.5/1.0 | |
| default | Tradability | 26.64% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.384 vs 1.5/2.5 → ✅
- Win Rate: 0.959 vs 0.5/0.55 → ✅
- IC: 0.143 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.752 vs 1.5/1.0 → ❌
- Tradability: 0.266 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json