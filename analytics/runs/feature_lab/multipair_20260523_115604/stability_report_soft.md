# Multipair Feature Stability Report

- Index: `runs/feature_lab/multipair_20260523_115604/index.json`
- Пар в анализе: **36**

## Сводка классов

- 🟢 **STABLE_BOTH** (топ в long И short в ≥30% пар, согласованные знаки): **43**
- 🟢 **WEAK_STABLE** (топ в обоих в 20-30%): **17**
- 🟡 **LONG_ONLY** (топ в long ≥35%, short <20%): **3**
- 🟡 **SHORT_ONLY** (топ в short ≥35%, long <20%): **3**
- 🔴 **ADVERSARIAL_DIR** (топ в обоих но с противоположными знаками): **0**
- 🔴 **STAGE1_TRAP** (топ в no_mask ≥45%, в обоих направлениях <30%): **0**
- ⚪ **NOISE** (нестабильно): **12**

## Полная таблица

| Feature | Class | S1 rate | Long rate | Short rate | L avg perm | S avg perm | L pos% | S pos% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `volatility_agg_std` | LONG_ONLY | 42% | 25% | 11% | 0.00919 | 0.00359 | 100% | 100% |
| `trend_agg_range` | LONG_ONLY | 33% | 31% | 11% | 0.00690 | 0.00390 | 100% | 100% |
| `ichimoku_agg_max` | LONG_ONLY | 19% | 25% | 8% | 0.00753 | 0.00540 | 89% | 100% |
| `momentum_agg_min` | NOISE | 3% | 14% | 19% | 0.00580 | 0.00570 | 100% | 100% |
| `trend_agg_max` | NOISE | 8% | 14% | 14% | 0.00502 | 0.00606 | 100% | 100% |
| `trend_agg_mean` | NOISE | 8% | 8% | 11% | 0.00801 | 0.00350 | 100% | 100% |
| `volatility_agg_max` | NOISE | 6% | 11% | 3% | 0.00995 | 0.00457 | 100% | 100% |
| `trend_pca_pc2` | NOISE | 19% | 3% | 6% | 0.00508 | 0.00799 | 100% | 100% |
| `regime_agg_range` | NOISE | 0% | 14% | 3% | 0.00446 | 0.00126 | 100% | 100% |
| `macd_extended_agg_max` | NOISE | 0% | 0% | 6% | 0.00000 | 0.01419 | 0% | 100% |
| `swing_position_agg_max` | NOISE | 0% | 3% | 0% | 0.01459 | 0.00000 | 100% | 0% |
| `macd_extended_agg_mean` | NOISE | 0% | 0% | 3% | 0.00000 | 0.00723 | 0% | 100% |
| `swing_position_pca_pc1` | NOISE | 19% | 0% | 6% | 0.00000 | 0.00301 | 0% | 100% |
| `volume_agg_range` | NOISE | 3% | 6% | 0% | 0.00222 | 0.00000 | 100% | 0% |
| `volume_agg_mean` | NOISE | 3% | 0% | 3% | 0.00000 | 0.00125 | 0% | 100% |
| `volatility_agg_range` | SHORT_ONLY | 33% | 11% | 39% | 0.00859 | 0.00615 | 100% | 100% |
| `volatility_agg_mean` | SHORT_ONLY | 14% | 11% | 28% | 0.00540 | 0.01263 | 100% | 100% |
| `returns_agg_mean` | SHORT_ONLY | 17% | 14% | 28% | 0.00217 | 0.00337 | 100% | 100% |
| `returns_pca_pc2` | STABLE_BOTH | 33% | 39% | 36% | 0.01392 | 0.01345 | 100% | 100% |
| `sequence_patterns_agg_mean` | STABLE_BOTH | 25% | 42% | 42% | 0.01037 | 0.01171 | 100% | 100% |
| `time_agg_min` | STABLE_BOTH | 67% | 47% | 47% | 0.00755 | 0.01039 | 100% | 100% |
| `time_pca_pc2` | STABLE_BOTH | 6% | 31% | 36% | 0.01714 | 0.00794 | 100% | 100% |
| `macd_extended_pca_pc1` | STABLE_BOTH | 28% | 47% | 33% | 0.01155 | 0.00906 | 100% | 100% |
| `macd_extended_agg_range` | STABLE_BOTH | 36% | 39% | 47% | 0.00870 | 0.01057 | 100% | 100% |
| `volume_pca_pc1` | STABLE_BOTH | 28% | 44% | 33% | 0.00949 | 0.00954 | 88% | 100% |
| `volume_pca_pc2` | STABLE_BOTH | 53% | 33% | 44% | 0.01035 | 0.00744 | 100% | 100% |
| `sequence_patterns_pca_pc1` | STABLE_BOTH | 3% | 42% | 31% | 0.00796 | 0.01048 | 100% | 91% |
| `sequence_patterns_agg_std` | STABLE_BOTH | 19% | 28% | 39% | 0.00773 | 0.01044 | 100% | 93% |
| `multi_timeframe_pca_pc2` | STABLE_BOTH | 47% | 47% | 39% | 0.00933 | 0.00454 | 100% | 93% |
| `time_pca_pc1` | STABLE_BOTH | 22% | 47% | 28% | 0.00678 | 0.00849 | 100% | 100% |
| `microstructure_agg_range` | STABLE_BOTH | 19% | 25% | 39% | 0.00656 | 0.01011 | 100% | 100% |
| `macd_extended_pca_pc2` | STABLE_BOTH | 25% | 44% | 28% | 0.00645 | 0.00816 | 100% | 100% |
| `volume_agg_min` | STABLE_BOTH | 42% | 36% | 25% | 0.01131 | 0.00543 | 100% | 100% |
| `sequence_patterns_pca_pc2` | STABLE_BOTH | 50% | 33% | 39% | 0.00587 | 0.00770 | 100% | 100% |
| `swing_position_agg_range` | STABLE_BOTH | 39% | 39% | 33% | 0.00767 | 0.00576 | 100% | 92% |
| `multi_timeframe_agg_mean` | STABLE_BOTH | 33% | 25% | 28% | 0.00503 | 0.01200 | 100% | 100% |
| `regime_pca_pc2` | STABLE_BOTH | 33% | 33% | 25% | 0.00897 | 0.00561 | 100% | 100% |
| `sequence_patterns_agg_range` | STABLE_BOTH | 22% | 31% | 39% | 0.00771 | 0.00433 | 100% | 100% |
| `microstructure_pca_pc1` | STABLE_BOTH | 3% | 25% | 22% | 0.00875 | 0.00848 | 100% | 100% |
| `volume_agg_max` | STABLE_BOTH | 44% | 39% | 28% | 0.00663 | 0.00538 | 93% | 100% |
| `multi_timeframe_pca_pc1` | STABLE_BOTH | 56% | 25% | 36% | 0.00422 | 0.00883 | 100% | 100% |
| `microstructure_pca_pc2` | STABLE_BOTH | 42% | 39% | 22% | 0.00479 | 0.00787 | 100% | 100% |
| `trend_agg_min` | STABLE_BOTH | 39% | 28% | 42% | 0.00462 | 0.00642 | 100% | 100% |
| `volatility_agg_min` | STABLE_BOTH | 17% | 28% | 42% | 0.00593 | 0.00474 | 90% | 100% |
| `swing_position_agg_min` | STABLE_BOTH | 31% | 31% | 31% | 0.00404 | 0.00715 | 100% | 100% |
| `time_agg_range` | STABLE_BOTH | 44% | 25% | 31% | 0.00617 | 0.00606 | 100% | 100% |
| `swing_position_agg_mean` | STABLE_BOTH | 36% | 22% | 31% | 0.00805 | 0.00475 | 100% | 91% |
| `regime_agg_max` | STABLE_BOTH | 33% | 22% | 28% | 0.00628 | 0.00706 | 100% | 100% |
| `sequence_patterns_agg_min` | STABLE_BOTH | 22% | 31% | 28% | 0.00664 | 0.00418 | 91% | 100% |
| `returns_agg_std` | STABLE_BOTH | 31% | 28% | 28% | 0.00484 | 0.00652 | 100% | 100% |
| `microstructure_agg_max` | STABLE_BOTH | 31% | 22% | 22% | 0.00631 | 0.00778 | 100% | 100% |
| `swing_position_agg_std` | STABLE_BOTH | 22% | 22% | 28% | 0.00763 | 0.00475 | 100% | 90% |
| `ichimoku_agg_range` | STABLE_BOTH | 42% | 28% | 22% | 0.00600 | 0.00635 | 100% | 100% |
| `macd_extended_agg_min` | STABLE_BOTH | 25% | 36% | 47% | 0.00289 | 0.00448 | 92% | 100% |
| `microstructure_agg_mean` | STABLE_BOTH | 22% | 31% | 22% | 0.00641 | 0.00512 | 100% | 100% |
| `returns_agg_min` | STABLE_BOTH | 25% | 31% | 33% | 0.00465 | 0.00483 | 100% | 100% |
| `returns_pca_pc1` | STABLE_BOTH | 31% | 22% | 39% | 0.00641 | 0.00349 | 100% | 93% |
| `returns_agg_range` | STABLE_BOTH | 25% | 33% | 28% | 0.00504 | 0.00480 | 100% | 100% |
| `multi_timeframe_agg_min` | STABLE_BOTH | 47% | 42% | 25% | 0.00216 | 0.00559 | 100% | 100% |
| `volatility_pca_pc2` | STABLE_BOTH | 14% | 25% | 39% | 0.00477 | 0.00315 | 89% | 100% |
| `multi_timeframe_agg_std` | STABLE_BOTH | 36% | 25% | 31% | 0.00559 | 0.00268 | 100% | 82% |
| `regime_agg_min` | WEAK_STABLE | 47% | 19% | 33% | 0.00999 | 0.01169 | 100% | 100% |
| `ichimoku_pca_pc2` | WEAK_STABLE | 8% | 17% | 36% | 0.00870 | 0.01019 | 100% | 100% |
| `returns_agg_max` | WEAK_STABLE | 8% | 42% | 17% | 0.00563 | 0.01031 | 100% | 100% |
| `momentum_agg_range` | WEAK_STABLE | 14% | 22% | 17% | 0.00769 | 0.01368 | 100% | 100% |
| `regime_agg_mean` | WEAK_STABLE | 50% | 33% | 17% | 0.00629 | 0.01019 | 100% | 100% |
| `swing_position_pca_pc2` | WEAK_STABLE | 22% | 31% | 19% | 0.00880 | 0.00730 | 100% | 100% |
| `volatility_pca_pc1` | WEAK_STABLE | 14% | 19% | 33% | 0.00813 | 0.00587 | 100% | 100% |
| `ichimoku_agg_min` | WEAK_STABLE | 31% | 31% | 17% | 0.00803 | 0.00715 | 100% | 100% |
| `momentum_agg_max` | WEAK_STABLE | 56% | 19% | 28% | 0.00601 | 0.00725 | 100% | 100% |
| `regime_pca_pc1` | WEAK_STABLE | 17% | 31% | 19% | 0.00718 | 0.00472 | 100% | 100% |
| `regime_agg_std` | WEAK_STABLE | 8% | 25% | 17% | 0.00566 | 0.00806 | 100% | 100% |
| `multi_timeframe_agg_range` | WEAK_STABLE | 36% | 22% | 17% | 0.00989 | 0.00242 | 88% | 100% |
| `trend_pca_pc1` | WEAK_STABLE | 22% | 17% | 28% | 0.00365 | 0.00637 | 100% | 100% |
| `microstructure_agg_min` | WEAK_STABLE | 31% | 17% | 25% | 0.00477 | 0.00587 | 100% | 89% |
| `momentum_pca_pc1` | WEAK_STABLE | 3% | 17% | 31% | 0.00274 | 0.00611 | 100% | 100% |
| `ichimoku_pca_pc1` | WEAK_STABLE | 31% | 22% | 17% | 0.00334 | 0.00699 | 100% | 100% |
| `multi_timeframe_agg_max` | WEAK_STABLE | 28% | 17% | 19% | 0.00276 | 0.00451 | 100% | 100% |

## Рекомендованные feature sets

### Для PPR_LONG модели (46 фич)
```yaml
features:
  - returns_pca_pc2
  - sequence_patterns_agg_mean
  - time_agg_min
  - time_pca_pc2
  - macd_extended_pca_pc1
  - macd_extended_agg_range
  - volume_pca_pc1
  - volume_pca_pc2
  - sequence_patterns_pca_pc1
  - sequence_patterns_agg_std
  - multi_timeframe_pca_pc2
  - time_pca_pc1
  - microstructure_agg_range
  - macd_extended_pca_pc2
  - volume_agg_min
  - sequence_patterns_pca_pc2
  - swing_position_agg_range
  - multi_timeframe_agg_mean
  - regime_pca_pc2
  - sequence_patterns_agg_range
  - microstructure_pca_pc1
  - volume_agg_max
  - multi_timeframe_pca_pc1
  - microstructure_pca_pc2
  - trend_agg_min
  - volatility_agg_min
  - swing_position_agg_min
  - time_agg_range
  - swing_position_agg_mean
  - regime_agg_max
  - sequence_patterns_agg_min
  - returns_agg_std
  - microstructure_agg_max
  - swing_position_agg_std
  - ichimoku_agg_range
  - macd_extended_agg_min
  - microstructure_agg_mean
  - returns_agg_min
  - returns_pca_pc1
  - returns_agg_range
  - multi_timeframe_agg_min
  - volatility_pca_pc2
  - multi_timeframe_agg_std
  - volatility_agg_std
  - trend_agg_range
  - ichimoku_agg_max
```

### Для PPR_SHORT модели (46 фич)
```yaml
features:
  - returns_pca_pc2
  - sequence_patterns_agg_mean
  - time_agg_min
  - time_pca_pc2
  - macd_extended_pca_pc1
  - macd_extended_agg_range
  - volume_pca_pc1
  - volume_pca_pc2
  - sequence_patterns_pca_pc1
  - sequence_patterns_agg_std
  - multi_timeframe_pca_pc2
  - time_pca_pc1
  - microstructure_agg_range
  - macd_extended_pca_pc2
  - volume_agg_min
  - sequence_patterns_pca_pc2
  - swing_position_agg_range
  - multi_timeframe_agg_mean
  - regime_pca_pc2
  - sequence_patterns_agg_range
  - microstructure_pca_pc1
  - volume_agg_max
  - multi_timeframe_pca_pc1
  - microstructure_pca_pc2
  - trend_agg_min
  - volatility_agg_min
  - swing_position_agg_min
  - time_agg_range
  - swing_position_agg_mean
  - regime_agg_max
  - sequence_patterns_agg_min
  - returns_agg_std
  - microstructure_agg_max
  - swing_position_agg_std
  - ichimoku_agg_range
  - macd_extended_agg_min
  - microstructure_agg_mean
  - returns_agg_min
  - returns_pca_pc1
  - returns_agg_range
  - multi_timeframe_agg_min
  - volatility_pca_pc2
  - multi_timeframe_agg_std
  - volatility_agg_range
  - volatility_agg_mean
  - returns_agg_mean
```

### 🔴 ИСКЛЮЧИТЬ — STAGE1_TRAP (0 фич)
Эти фичи топовые на all-bars прогоне, но не работают на PPR-барах в обоих направлениях.
**Если бы делали отбор без mask — попали бы именно они.**
