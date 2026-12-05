# HMM screening run 20260612_083153

- Pair: `BTC/USDT:USDT` | TF: `1h` | Range: `20250101-20260101`
- Groups: `['hmm']` | Features: 16
- Masks: `['always_on', 'ppr_any']` | Horizon: 24 | Targets: 31
- Features: ['hmm__hl_volregime_p_high', 'hmm__hl_volregime_surprise', 'hmm__hl_volregime_dwell', 'hmm__hl_volregime_pswitch', 'hmm__hl_surprise', 'hmm__hl_entropy', 'hmm__hl_regime3_p0', 'hmm__hl_regime3_p1', 'hmm__hl_regime3_p2', 'hmm__hl_regime3_state', 'hmm__hl_regime3_exp_ret', 'hmm__hl_regime3_exp_vol', 'hmm__hl_regime3_surprise', 'hmm__sm_volregime_p_high', 'hmm__sm_volregime_surprise', 'hmm__sm_surprise']

⚠️ **C1 — global fit, lookahead LEAK.** Скрининг отвечает на вопрос «есть ли у HMM-фич предсказательный сигнал», НЕ на «готовы ли они к live». Решение о выживших и перевод на causal (C2) — отдельный шаг.

Файлы: `<mask>_perm_matrix.csv`, `<mask>_mi_matrix.csv`, `report_<mask>.md`.