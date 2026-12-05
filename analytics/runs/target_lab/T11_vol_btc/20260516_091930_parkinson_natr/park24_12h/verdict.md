# Target Lab Report: parkinson_natr_btc_1h_park24_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -4.622 | 1.5/2.5 | |
| default | Win Rate | 44.50% | 0.50/0.55 | |
| default | IC | -0.2133 | 0.02/0.04 | |
| default | Stability σ | 46.168 | 1.5/1.0 | |
| default | Tradability | 2127.81% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -4.622 vs 1.5/2.5 → ❌
- Win Rate: 0.445 vs 0.5/0.55 → ❌
- IC: 0.213 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 46.168 vs 1.5/1.0 → ❌
- Tradability: 21.278 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json