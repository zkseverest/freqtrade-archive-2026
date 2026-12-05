# Target Lab Report: TON_sma50_16h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.457 | 1.5/2.5 | |
| default | Win Rate | 90.78% | 0.50/0.55 | |
| default | IC | 0.4204 | 0.02/0.04 | |
| default | Stability σ | 6.192 | 1.5/1.0 | |
| default | Tradability | 52.26% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.457 vs 1.5/2.5 → ✅
- Win Rate: 0.908 vs 0.5/0.55 → ✅
- IC: 0.420 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.192 vs 1.5/1.0 → ❌
- Tradability: 0.523 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json