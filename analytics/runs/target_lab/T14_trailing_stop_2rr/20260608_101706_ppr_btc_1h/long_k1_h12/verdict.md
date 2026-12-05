# Target Lab Report: trailing_stop_2rr_ppr_btc_1h_long_k1_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 6.693 | 1.5/2.5 | |
| default | Win Rate | 68.93% | 0.50/0.55 | |
| default | IC | -0.0252 | 0.02/0.04 | |
| default | Stability σ | 8.039 | 1.5/1.0 | |
| default | Tradability | 3636.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 6.693 vs 1.5/2.5 → ✅
- Win Rate: 0.689 vs 0.5/0.55 → ✅
- IC: 0.025 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 8.039 vs 1.5/1.0 → ❌
- Tradability: 36.363 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json