# Target Lab Report: triple_barrier_btc_1h_N12_K1_5

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.031 | 1.5/2.5 | |
| default | Win Rate | 78.53% | 0.50/0.55 | |
| default | IC | 0.0229 | 0.02/0.04 | |
| default | Stability σ | 21.013 | 1.5/1.0 | |
| default | Tradability | 4239.29% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.031 vs 1.5/2.5 → ✅
- Win Rate: 0.785 vs 0.5/0.55 → ✅
- IC: 0.023 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 21.013 vs 1.5/1.0 → ❌
- Tradability: 42.393 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json