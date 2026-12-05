# Target Lab Report: TON_ema20_16h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.423 | 1.5/2.5 | |
| default | Win Rate | 97.25% | 0.50/0.55 | |
| default | IC | 0.1897 | 0.02/0.04 | |
| default | Stability σ | 4.773 | 1.5/1.0 | |
| default | Tradability | 2536.43% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.423 vs 1.5/2.5 → ✅
- Win Rate: 0.972 vs 0.5/0.55 → ✅
- IC: 0.190 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.773 vs 1.5/1.0 → ❌
- Tradability: 25.364 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json