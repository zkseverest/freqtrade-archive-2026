# Target Lab Report: excursion_atr_btc_1h_short_mfe_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -23.254 | 1.5/2.5 | |
| default | Win Rate | 35.94% | 0.50/0.55 | |
| default | IC | -0.0924 | 0.02/0.04 | |
| default | Stability σ | 7.567 | 1.5/1.0 | |
| default | Tradability | 11040.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -23.254 vs 1.5/2.5 → ❌
- Win Rate: 0.359 vs 0.5/0.55 → ❌
- IC: 0.092 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.567 vs 1.5/1.0 → ❌
- Tradability: 110.404 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json