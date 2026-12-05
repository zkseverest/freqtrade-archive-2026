# Target Lab Report: volume_regime_shift_btc_1h_p48_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -8.777 | 1.5/2.5 | |
| default | Win Rate | 42.98% | 0.50/0.55 | |
| default | IC | 0.2858 | 0.02/0.04 | |
| default | Stability σ | 56.767 | 1.5/1.0 | |
| default | Tradability | 2585.07% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -8.777 vs 1.5/2.5 → ❌
- Win Rate: 0.430 vs 0.5/0.55 → ❌
- IC: 0.286 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 56.767 vs 1.5/1.0 → ❌
- Tradability: 25.851 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json