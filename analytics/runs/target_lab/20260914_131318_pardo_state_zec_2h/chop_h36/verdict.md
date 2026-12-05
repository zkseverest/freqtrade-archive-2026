# Target Lab Report: pardo_state_zec_2h_chop_h36

**Pair:** ZEC/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20210101-20260901  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 7.514 | 1.5/2.5 | |
| default | Win Rate | 49.95% | 0.50/0.55 | |
| default | IC | -0.0596 | 0.02/0.04 | |
| default | Stability σ | 16.470 | 1.5/1.0 | |
| default | Tradability | 50815.56% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 7.514 vs 1.5/2.5 → ✅
- Win Rate: 0.499 vs 0.5/0.55 → ❌
- IC: 0.060 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 16.470 vs 1.5/1.0 → ❌
- Tradability: 508.156 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json