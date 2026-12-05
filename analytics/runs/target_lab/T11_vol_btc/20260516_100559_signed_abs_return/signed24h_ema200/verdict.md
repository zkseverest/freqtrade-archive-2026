# Target Lab Report: signed_abs_return_btc_1h_signed24h_ema200

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -0.585 | 1.5/2.5 | |
| default | Win Rate | 49.50% | 0.50/0.55 | |
| default | IC | 0.7232 | 0.02/0.04 | |
| default | Stability σ | 7.373 | 1.5/1.0 | |
| default | Tradability | 7820.02% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -0.585 vs 1.5/2.5 → ❌
- Win Rate: 0.495 vs 0.5/0.55 → ❌
- IC: 0.723 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.373 vs 1.5/1.0 → ❌
- Tradability: 78.200 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json