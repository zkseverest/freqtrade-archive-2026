# Target Lab Report: LTC_ema50_8h

**Pair:** LTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.876 | 1.5/2.5 | |
| default | Win Rate | 82.53% | 0.50/0.55 | |
| default | IC | 0.6487 | 0.02/0.04 | |
| default | Stability σ | 26.690 | 1.5/1.0 | |
| default | Tradability | 5297.10% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.876 vs 1.5/2.5 → ✅
- Win Rate: 0.825 vs 0.5/0.55 → ✅
- IC: 0.649 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 26.690 vs 1.5/1.0 → ❌
- Tradability: 52.971 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json