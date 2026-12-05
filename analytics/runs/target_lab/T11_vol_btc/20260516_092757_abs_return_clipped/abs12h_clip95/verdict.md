# Target Lab Report: abs_return_clipped_btc_1h_abs12h_clip95

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 0.885 | 1.5/2.5 | |
| default | Win Rate | 52.56% | 0.50/0.55 | |
| default | IC | -0.1558 | 0.02/0.04 | |
| default | Stability σ | 36.457 | 1.5/1.0 | |
| default | Tradability | 7972.97% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 0.885 vs 1.5/2.5 → ❌
- Win Rate: 0.526 vs 0.5/0.55 → ⚠️
- IC: 0.156 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 36.457 vs 1.5/1.0 → ❌
- Tradability: 79.730 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json