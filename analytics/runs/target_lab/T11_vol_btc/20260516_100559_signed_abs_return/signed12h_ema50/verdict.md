# Target Lab Report: signed_abs_return_btc_1h_signed12h_ema50

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -0.849 | 1.5/2.5 | |
| default | Win Rate | 49.55% | 0.50/0.55 | |
| default | IC | 0.7203 | 0.02/0.04 | |
| default | Stability σ | 37.020 | 1.5/1.0 | |
| default | Tradability | 7767.75% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -0.849 vs 1.5/2.5 → ❌
- Win Rate: 0.495 vs 0.5/0.55 → ❌
- IC: 0.720 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 37.020 vs 1.5/1.0 → ❌
- Tradability: 77.678 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json