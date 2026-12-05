# Target Lab Report: pardo_state_zec_2h_range_h36

**Pair:** ZEC/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20210101-20260901  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 7.531 | 1.5/2.5 | |
| default | Win Rate | 49.97% | 0.50/0.55 | |
| default | IC | -0.1606 | 0.02/0.04 | |
| default | Stability σ | 16.505 | 1.5/1.0 | |
| default | Tradability | 5932.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 7.531 vs 1.5/2.5 → ✅
- Win Rate: 0.500 vs 0.5/0.55 → ❌
- IC: 0.161 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 16.505 vs 1.5/1.0 → ❌
- Tradability: 59.326 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json