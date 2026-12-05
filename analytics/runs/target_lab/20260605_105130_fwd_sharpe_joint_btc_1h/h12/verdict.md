# Target Lab Report: fwd_sharpe_joint_btc_1h_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 74.783 | 1.5/2.5 | |
| default | Win Rate | 100.00% | 0.50/0.55 | |
| default | IC | -0.0575 | 0.02/0.04 | |
| default | Stability σ | 13.635 | 1.5/1.0 | |
| default | Tradability | 3864.41% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 74.783 vs 1.5/2.5 → ✅
- Win Rate: 1.000 vs 0.5/0.55 → ✅
- IC: 0.057 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.635 vs 1.5/1.0 → ❌
- Tradability: 38.644 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json