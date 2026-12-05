# Target Lab Report: IOTA_ema50_24h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.793 | 1.5/2.5 | |
| default | Win Rate | 97.21% | 0.50/0.55 | |
| default | IC | 0.3100 | 0.02/0.04 | |
| default | Stability σ | 6.297 | 1.5/1.0 | |
| default | Tradability | 37.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.793 vs 1.5/2.5 → ✅
- Win Rate: 0.972 vs 0.5/0.55 → ✅
- IC: 0.310 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.297 vs 1.5/1.0 → ❌
- Tradability: 0.372 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json