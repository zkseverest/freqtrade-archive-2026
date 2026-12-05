# Target Lab Report: BTC_ema20_16h

**Pair:** BTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.436 | 1.5/2.5 | |
| default | Win Rate | 96.42% | 0.50/0.55 | |
| default | IC | 0.1458 | 0.02/0.04 | |
| default | Stability σ | 4.696 | 1.5/1.0 | |
| default | Tradability | 27.09% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.436 vs 1.5/2.5 → ✅
- Win Rate: 0.964 vs 0.5/0.55 → ✅
- IC: 0.146 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.696 vs 1.5/1.0 → ❌
- Tradability: 0.271 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json