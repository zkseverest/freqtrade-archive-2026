# HMM campaign — mask `ppr_any`

> ⚠️ **C1 global fit, LEAK.** perm = «есть ли сигнал», НЕ прод-готовность.

Пар: 36 | таргетов: 8 | фич: 22

## Between-pairs presence (per-pair, без усреднения по парам)

`pairs_present` — в скольки парах фича ≥1 раз в final (из 36). `total_hits` — сумма по (pair×target) из 288. `median_perm` — медиана perm по парам (где фича в final).

| Feature | pairs_present | total_hits | max/pair | median_perm |
|---|---|---|---|---|
| `hmm__hl_rv3_4h_surprise` | 36/36 | 149 | 8 | 0.01327 |
| `hmm__hl_trend2_1h_surprise` | 36/36 | 145 | 7 | 0.01213 |
| `hmm__hl_rv3_1d_surprise` | 36/36 | 145 | 8 | 0.01470 |
| `hmm__hl_rv2_1h_phigh` | 36/36 | 142 | 8 | 0.01024 |
| `hmm__sm_vol3_1h_phigh` | 36/36 | 137 | 8 | 0.00979 |
| `hmm__hl_rv3_1h_entropy` | 35/36 | 152 | 7 | 0.00928 |
| `hmm__hl_ret2_1h_surprise` | 35/36 | 150 | 8 | 0.00952 |
| `hmm__hl_trend2_1h_dwell` | 35/36 | 146 | 7 | 0.01488 |
| `hmm__hl_rv3_4h_p0` | 35/36 | 121 | 7 | 0.00875 |
| `hmm__hl_vol2_1h_dwell` | 35/36 | 120 | 8 | 0.01214 |
| `hmm__hl_vol2_1h_entropy` | 35/36 | 117 | 8 | 0.00670 |
| `hmm__hl_ret3_1h_entropy` | 34/36 | 149 | 8 | 0.00884 |
| `hmm__hl_trend3_1h_p2` | 34/36 | 136 | 7 | 0.01742 |
| `hmm__hl_trend2_1h_phigh` | 34/36 | 127 | 6 | 0.01494 |
| `hmm__hl_ret2_1h_entropy` | 34/36 | 121 | 6 | 0.00731 |
| `hmm__hl_trend3_1h_p1` | 33/36 | 130 | 8 | 0.01904 |
| `hmm__hl_rv3_4h_p2` | 33/36 | 115 | 7 | 0.00968 |
| `hmm__hl_rv3_1d_p1` | 33/36 | 103 | 6 | 0.00543 |
| `hmm__hl_vol2_1d_surprise` | 32/36 | 139 | 7 | 0.01381 |
| `hmm__hl_rv3_1d_p0` | 31/36 | 126 | 8 | 0.01120 |
| `hmm__hl_rv3_1d_p2` | 30/36 | 112 | 7 | 0.00940 |
| `hmm__hl_vol2_4h_phigh` | 25/36 | 102 | 7 | 0.00879 |

## Per-pair топ-3 фичи (по числу таргетов в final)

- **1000SHIB/USDT:USDT**: `hmm__hl_rv3_4h_surprise`(8), `hmm__hl_rv3_1d_p0`(8), `hmm__hl_vol2_1h_dwell`(7)
- **1INCH/USDT:USDT**: `hmm__hl_rv3_1d_p0`(8), `hmm__hl_rv2_1h_phigh`(6), `hmm__hl_rv3_4h_surprise`(6)
- **AAVE/USDT:USDT**: `hmm__hl_rv3_4h_p0`(7), `hmm__hl_ret2_1h_entropy`(6), `hmm__hl_rv3_4h_surprise`(6)
- **ADA/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(8), `hmm__hl_vol2_1h_dwell`(7), `hmm__hl_vol2_1h_entropy`(6)
- **ARPA/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(7), `hmm__hl_rv3_1h_entropy`(7), `hmm__hl_rv3_1d_p0`(7)
- **ATOM/USDT:USDT**: `hmm__hl_ret2_1h_surprise`(8), `hmm__hl_trend2_1h_dwell`(7), `hmm__hl_rv3_4h_surprise`(6)
- **AVAX/USDT:USDT**: `hmm__hl_vol2_1d_surprise`(7), `hmm__hl_vol2_4h_phigh`(6), `hmm__hl_rv3_1d_surprise`(6)
- **BAND/USDT:USDT**: `hmm__hl_rv3_1d_p0`(7), `hmm__hl_rv2_1h_phigh`(6), `hmm__hl_rv3_4h_surprise`(6)
- **BCH/USDT:USDT**: `hmm__hl_trend3_1h_p2`(6), `hmm__hl_ret3_1h_entropy`(5), `hmm__hl_rv3_1h_entropy`(5)
- **BNB/USDT:USDT**: `hmm__hl_ret2_1h_surprise`(6), `hmm__hl_rv3_4h_surprise`(6), `hmm__hl_trend2_1h_surprise`(5)
- **BTC/USDT:USDT**: `hmm__hl_trend3_1h_p2`(7), `hmm__hl_vol2_1h_entropy`(6), `hmm__hl_rv3_1d_surprise`(6)
- **DASH/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(6), `hmm__hl_rv2_1h_phigh`(6), `hmm__hl_trend3_1h_p1`(6)
- **DOGE/USDT:USDT**: `hmm__hl_rv3_1d_p0`(7), `hmm__hl_rv2_1h_phigh`(6), `hmm__hl_vol2_1d_surprise`(6)
- **DOT/USDT:USDT**: `hmm__hl_rv3_4h_p2`(7), `hmm__hl_vol2_1d_surprise`(6), `hmm__hl_trend3_1h_p2`(5)
- **EGLD/USDT:USDT**: `hmm__hl_vol2_4h_phigh`(7), `hmm__hl_rv3_1h_entropy`(6), `hmm__hl_trend2_1h_surprise`(6)
- **ENJ/USDT:USDT**: `hmm__hl_trend2_1h_phigh`(6), `hmm__hl_ret2_1h_entropy`(5), `hmm__hl_ret3_1h_entropy`(5)
- **ETH/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(8), `hmm__hl_ret3_1h_entropy`(7), `hmm__hl_rv3_1d_p2`(7)
- **FIL/USDT:USDT**: `hmm__hl_vol2_1d_surprise`(6), `hmm__hl_rv3_4h_p0`(5), `hmm__hl_trend3_1h_p1`(4)
- **HBAR/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(6), `hmm__hl_ret2_1h_surprise`(6), `hmm__hl_trend3_1h_p1`(6)
- **IOTA/USDT:USDT**: `hmm__hl_rv3_1d_p0`(8), `hmm__hl_rv3_1h_entropy`(6), `hmm__hl_trend3_1h_p2`(6)
- **LINK/USDT:USDT**: `hmm__hl_rv3_1d_p0`(7), `hmm__hl_trend2_1h_dwell`(7), `hmm__hl_rv3_1h_entropy`(6)
- **LTC/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(6), `hmm__hl_ret2_1h_entropy`(6), `hmm__hl_trend2_1h_dwell`(6)
- **NEAR/USDT:USDT**: `hmm__hl_vol2_1d_surprise`(6), `hmm__hl_trend2_1h_surprise`(6), `hmm__hl_rv3_1d_surprise`(6)
- **OP/USDT:USDT**: `hmm__hl_vol2_1h_entropy`(8), `hmm__hl_ret3_1h_entropy`(7), `hmm__hl_rv2_1h_phigh`(6)
- **POL/USDT:USDT**: `hmm__hl_ret2_1h_surprise`(8), `hmm__hl_trend2_1h_surprise`(6), `hmm__hl_rv3_1d_surprise`(6)
- **QTUM/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(7), `hmm__hl_trend2_1h_phigh`(6), `hmm__hl_rv3_1d_p2`(6)
- **SOL/USDT:USDT**: `hmm__sm_vol3_1h_phigh`(8), `hmm__hl_rv3_1h_entropy`(7), `hmm__hl_trend2_1h_dwell`(6)
- **SUI/USDT:USDT**: `hmm__hl_ret2_1h_surprise`(7), `hmm__hl_rv3_4h_surprise`(7), `hmm__hl_rv3_1d_surprise`(6)
- **SUSHI/USDT:USDT**: `hmm__hl_trend3_1h_p1`(8), `hmm__hl_ret2_1h_surprise`(7), `hmm__hl_rv3_1h_entropy`(6)
- **TAO/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(7), `hmm__hl_trend2_1h_phigh`(6), `hmm__hl_trend2_1h_surprise`(6)
- **TON/USDT:USDT**: `hmm__hl_rv3_4h_surprise`(8), `hmm__hl_rv3_1h_entropy`(7), `hmm__hl_trend2_1h_surprise`(6)
- **TRX/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(8), `hmm__sm_vol3_1h_phigh`(8), `hmm__hl_rv3_1d_p1`(6)
- **XLM/USDT:USDT**: `hmm__hl_vol2_1h_entropy`(8), `hmm__hl_rv2_1h_phigh`(7), `hmm__hl_ret3_1h_entropy`(7)
- **XMR/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(8), `hmm__hl_trend3_1h_p1`(8), `hmm__hl_trend2_1h_surprise`(7)
- **XRP/USDT:USDT**: `hmm__hl_rv2_1h_phigh`(8), `hmm__hl_vol2_1h_dwell`(7), `hmm__hl_rv3_1h_entropy`(6)
- **ZEC/USDT:USDT**: `hmm__hl_trend2_1h_dwell`(7), `hmm__hl_rv2_1h_phigh`(6), `hmm__hl_rv3_4h_p0`(5)