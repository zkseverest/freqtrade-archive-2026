# Target Lab Report: excursion_atr_btc_1h_long_ratio_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.933 | 1.5/2.5 | |
| default | Win Rate | 84.41% | 0.50/0.55 | |
| default | IC | -0.0338 | 0.02/0.04 | |
| default | Stability σ | 2.426 | 1.5/1.0 | |
| default | Tradability | 6428.49% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.933 vs 1.5/2.5 → ✅
- Win Rate: 0.844 vs 0.5/0.55 → ✅
- IC: 0.034 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 2.426 vs 1.5/1.0 → ❌
- Tradability: 64.285 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json