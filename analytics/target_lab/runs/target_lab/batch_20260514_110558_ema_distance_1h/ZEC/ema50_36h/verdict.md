# Target Lab Report: ZEC_ema50_36h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.268 | 1.5/2.5 | |
| default | Win Rate | 98.09% | 0.50/0.55 | |
| default | IC | 0.1856 | 0.02/0.04 | |
| default | Stability σ | 10.618 | 1.5/1.0 | |
| default | Tradability | 32.08% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.268 vs 1.5/2.5 → ✅
- Win Rate: 0.981 vs 0.5/0.55 → ✅
- IC: 0.186 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.618 vs 1.5/1.0 → ❌
- Tradability: 0.321 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json