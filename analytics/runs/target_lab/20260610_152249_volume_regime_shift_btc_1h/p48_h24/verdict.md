# Target Lab Report: volume_regime_shift_btc_1h_p48_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -10.597 | 1.5/2.5 | |
| default | Win Rate | 42.17% | 0.50/0.55 | |
| default | IC | 0.2907 | 0.02/0.04 | |
| default | Stability σ | 10.651 | 1.5/1.0 | |
| default | Tradability | 1473.35% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -10.597 vs 1.5/2.5 → ❌
- Win Rate: 0.422 vs 0.5/0.55 → ❌
- IC: 0.291 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.651 vs 1.5/1.0 → ❌
- Tradability: 14.734 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json