#!/bin/bash
# Регрессия правки П1 / П2 движка pf2 (23.10.2026, агенты 01+07): портфельные конфиги 2025 (pfb1/2/3_reg) на исправленном движке
# strategies_macross2h_pf2fix против эталонных zip 21.10 (движок до правки) — посделочно с ордерами. Прогоны по одному:
# на ВПС2 параллельно работает фабрика другой сессии; перед каждым прогоном ждём свободной памяти.
cd /root/freqtrade-ai || exit 1
R=runs/_pf_run.sh; E=strategies_macross2h_pf2fix; Z=backtest_results/m2h/m2h; L=audit1023/fixreg.log
wait_mem() {  # $1 — нужно МБ свободной памяти
  while [ "$(awk '/MemAvailable/ {print int($2/1024)}' /proc/meminfo)" -lt "$1" ]; do sleep 60; done
}
echo "[$(date -u +%T)] старт" >> $L
wait_mem 2500; PF_MEM=2g bash $R m2h/pfb1_reg 2025 MACrossBaseline_2h $E - - _fix >> $L 2>&1
echo -n "pfb1_reg 2025: " >> $L; python3 audit1023/zip_trades_equal.py $Z/pfb1_reg_2025.zip $Z/pfb1_reg_2025_fix.zip >> $L 2>&1
for c in pfb2_reg pfb3_reg; do
  wait_mem 3300; PF_MEM=3g bash $R m2h/$c 2025 MACrossFreqAI_2h $E freqai_models_macross2h_pf XGBoostMultiMACross _fix >> $L 2>&1
  echo -n "$c 2025: " >> $L; python3 audit1023/zip_trades_equal.py $Z/${c}_2025.zip $Z/${c}_2025_fix.zip >> $L 2>&1
done
echo "[$(date -u +%T)] ВСЁ ГОТОВО" >> $L; touch audit1023/fixreg.done
