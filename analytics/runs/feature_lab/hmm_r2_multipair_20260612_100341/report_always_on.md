# HMM campaign — mask `always_on`

> ⚠️ **C1 global fit, LEAK.** perm = «есть ли сигнал», НЕ прод-готовность.

Пар: 36 | таргетов: 8 | фич: 22

## Between-pairs presence (per-pair, без усреднения по парам)

`pairs_present` — в скольки парах фича ≥1 раз в final (из 36). `total_hits` — сумма по (pair×target) из 288. `median_perm` — медиана perm по парам (где фича в final).

| Feature | pairs_present | total_hits | max/pair | median_perm |
|---|---|---|---|---|
| `hmm__hl_ret2_1h_surprise` | 36/36 | 198 | 8 | 0.00136 |
| `hmm__hl_rv3_1d_surprise` | 36/36 | 196 | 8 | 0.02606 |
| `hmm__hl_rv3_4h_surprise` | 36/36 | 182 | 8 | 0.00679 |
| `hmm__hl_rv3_1h_entropy` | 36/36 | 179 | 8 | 0.00345 |
| `hmm__sm_vol3_1h_phigh` | 36/36 | 171 | 8 | 0.00762 |
| `hmm__hl_trend2_1h_surprise` | 36/36 | 167 | 8 | 0.00258 |
| `hmm__hl_vol2_1d_surprise` | 36/36 | 166 | 8 | 0.01849 |
| `hmm__hl_ret3_1h_entropy` | 36/36 | 165 | 8 | 0.00388 |
| `hmm__hl_rv2_1h_phigh` | 36/36 | 163 | 8 | 0.00525 |
| `hmm__hl_vol2_1h_entropy` | 36/36 | 158 | 8 | 0.00306 |
| `hmm__hl_trend2_1h_dwell` | 35/36 | 141 | 8 | 0.01264 |
| `hmm__hl_trend3_1h_p2` | 34/36 | 194 | 8 | 0.01349 |
| `hmm__hl_rv3_1d_p0` | 34/36 | 178 | 8 | 0.01161 |
| `hmm__hl_rv3_1d_p2` | 34/36 | 162 | 8 | 0.01500 |
| `hmm__hl_rv3_4h_p0` | 34/36 | 161 | 8 | 0.00739 |
| `hmm__hl_trend2_1h_phigh` | 34/36 | 159 | 8 | 0.00743 |
| `hmm__hl_rv3_4h_p2` | 34/36 | 151 | 8 | 0.00782 |
| `hmm__hl_ret2_1h_entropy` | 34/36 | 143 | 8 | 0.00258 |
| `hmm__hl_trend3_1h_p1` | 33/36 | 181 | 8 | 0.00838 |
| `hmm__hl_vol2_1h_dwell` | 33/36 | 147 | 8 | 0.01105 |
| `hmm__hl_rv3_1d_p1` | 33/36 | 134 | 7 | 0.01393 |
| `hmm__hl_vol2_4h_phigh` | 27/36 | 138 | 8 | 0.01156 |

## Per-pair топ-3 фичи (по числу таргетов в final)

- **1000SHIB/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(8), `hmm__hl_vol2_1h_dwell`(7), `hmm__hl_trend2_1h_dwell`(7)
- **1INCH/USDT:USDT**: `hmm__hl_trend3_1h_p2`(8), `hmm__hl_vol2_1h_entropy`(7), `hmm__hl_rv3_1d_p0`(7)
- **AAVE/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(8), `hmm__hl_rv3_1d_p0`(8), `hmm__hl_vol2_1d_surprise`(8)
- **ADA/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(8), `hmm__hl_ret3_1h_entropy`(8), `hmm__hl_rv3_1d_surprise`(8)
- **ARPA/USDT:USDT**: `hmm__hl_trend3_1h_p2`(7), `hmm__hl_rv3_1h_entropy`(7), `hmm__hl_ret2_1h_surprise`(6)
- **ATOM/USDT:USDT**: `hmm__hl_vol2_1h_entropy`(8), `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_rv3_4h_p0`(8)
- **AVAX/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(8), `hmm__hl_rv3_1d_p0`(8), `hmm__hl_rv3_4h_p0`(8)
- **BAND/USDT:USDT**: `hmm__hl_rv3_4h_p0`(8), `hmm__hl_rv3_1h_entropy`(8), `hmm__hl_rv3_1d_p0`(8)
- **BCH/USDT:USDT**: `hmm__hl_trend3_1h_p1`(8), `hmm__hl_vol2_1h_dwell`(6), `hmm__hl_rv3_4h_surprise`(6)
- **BNB/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(7), `hmm__hl_trend3_1h_p2`(7), `hmm__hl_trend3_1h_p1`(6)
- **BTC/USDT:USDT**: `hmm__hl_trend3_1h_p1`(8), `hmm__hl_rv3_4h_p0`(7), `hmm__hl_rv3_1d_surprise`(7)
- **DASH/USDT:USDT**: `hmm__hl_rv3_4h_p2`(8), `hmm__hl_trend2_1h_dwell`(8), `hmm__hl_trend3_1h_p1`(7)
- **DOGE/USDT:USDT**: `hmm__hl_ret2_1h_entropy`(8), `hmm__hl_rv3_1d_surprise`(8), `hmm__hl_ret3_1h_entropy`(7)
- **DOT/USDT:USDT**: `hmm__hl_rv2_1h_phigh`(8), `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_trend3_1h_p2`(8)
- **EGLD/USDT:USDT**: `hmm__sm_vol3_1h_phigh`(8), `hmm__hl_trend3_1h_p1`(7), `hmm__hl_trend3_1h_p2`(7)
- **ENJ/USDT:USDT**: `hmm__hl_ret2_1h_surprise`(7), `hmm__hl_rv3_1h_entropy`(7), `hmm__hl_ret2_1h_entropy`(6)
- **ETH/USDT:USDT**: `hmm__hl_trend3_1h_p2`(8), `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_rv3_1d_surprise`(8)
- **FIL/USDT:USDT**: `hmm__hl_ret2_1h_surprise`(8), `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_trend2_1h_surprise`(7)
- **HBAR/USDT:USDT**: `hmm__hl_rv3_4h_surprise`(8), `hmm__hl_trend3_1h_p2`(7), `hmm__hl_rv3_1d_p1`(7)
- **IOTA/USDT:USDT**: `hmm__hl_rv3_4h_p0`(8), `hmm__hl_rv3_1d_p2`(8), `hmm__hl_vol2_1d_surprise`(7)
- **LINK/USDT:USDT**: `hmm__hl_vol2_1d_surprise`(8), `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_trend3_1h_p2`(7)
- **LTC/USDT:USDT**: `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_rv3_1d_p1`(7), `hmm__hl_rv3_4h_p2`(7)
- **NEAR/USDT:USDT**: `hmm__hl_vol2_1h_entropy`(7), `hmm__hl_rv2_1h_phigh`(7), `hmm__hl_rv3_1d_surprise`(7)
- **OP/USDT:USDT**: `hmm__hl_rv3_1d_p2`(8), `hmm__hl_trend2_1h_surprise`(8), `hmm__hl_rv3_1h_entropy`(7)
- **POL/USDT:USDT**: `hmm__sm_vol3_1h_phigh`(8), `hmm__hl_trend2_1h_surprise`(8), `hmm__hl_trend2_1h_phigh`(7)
- **QTUM/USDT:USDT**: `hmm__hl_vol2_1d_surprise`(8), `hmm__hl_trend2_1h_phigh`(8), `hmm__hl_rv3_1d_surprise`(8)
- **SOL/USDT:USDT**: `hmm__hl_trend3_1h_p1`(8), `hmm__sm_vol3_1h_phigh`(8), `hmm__hl_ret2_1h_surprise`(7)
- **SUI/USDT:USDT**: `hmm__hl_rv3_1d_surprise`(8), `hmm__hl_ret2_1h_surprise`(7), `hmm__hl_rv3_4h_surprise`(7)
- **SUSHI/USDT:USDT**: `hmm__hl_vol2_1h_entropy`(8), `hmm__hl_ret2_1h_surprise`(7), `hmm__hl_rv3_1d_p2`(7)
- **TAO/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(8), `hmm__hl_trend3_1h_p1`(8), `hmm__hl_rv3_1d_surprise`(8)
- **TON/USDT:USDT**: `hmm__hl_ret2_1h_entropy`(7), `hmm__hl_rv3_1d_p0`(7), `hmm__hl_rv3_4h_p2`(7)
- **TRX/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(8), `hmm__hl_trend3_1h_p2`(8), `hmm__hl_rv3_4h_p2`(8)
- **XLM/USDT:USDT**: `hmm__hl_trend3_1h_p1`(8), `hmm__hl_vol2_4h_phigh`(8), `hmm__hl_vol2_1d_surprise`(7)
- **XMR/USDT:USDT**: `hmm__hl_trend3_1h_p1`(8), `hmm__hl_trend2_1h_surprise`(8), `hmm__hl_rv3_1d_surprise`(8)
- **XRP/USDT:USDT**: `hmm__hl_vol2_1h_dwell`(7), `hmm__hl_rv3_1h_entropy`(6), `hmm__hl_trend3_1h_p1`(6)
- **ZEC/USDT:USDT**: `hmm__hl_ret3_1h_entropy`(8), `hmm__hl_trend3_1h_p1`(8), `hmm__hl_ret2_1h_entropy`(7)