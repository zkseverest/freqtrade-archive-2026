# Target Lab Report: pardo_state_zec_2h_er_h72

**Pair:** ZEC/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20210101-20260901  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 10.738 | 1.5/2.5 | |
| default | Win Rate | 51.80% | 0.50/0.55 | |
| default | IC | -0.0444 | 0.02/0.04 | |
| default | Stability σ | 23.456 | 1.5/1.0 | |
| default | Tradability | 72.01% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 10.738 vs 1.5/2.5 → ✅
- Win Rate: 0.518 vs 0.5/0.55 → ⚠️
- IC: 0.044 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.456 vs 1.5/1.0 → ❌
- Tradability: 0.720 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json