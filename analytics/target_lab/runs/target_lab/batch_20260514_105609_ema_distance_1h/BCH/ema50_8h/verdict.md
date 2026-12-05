# Target Lab Report: BCH_ema50_8h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.579 | 1.5/2.5 | |
| default | Win Rate | 82.61% | 0.50/0.55 | |
| default | IC | 0.6510 | 0.02/0.04 | |
| default | Stability σ | 14.303 | 1.5/1.0 | |
| default | Tradability | 5786.58% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.579 vs 1.5/2.5 → ✅
- Win Rate: 0.826 vs 0.5/0.55 → ✅
- IC: 0.651 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.303 vs 1.5/1.0 → ❌
- Tradability: 57.866 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json