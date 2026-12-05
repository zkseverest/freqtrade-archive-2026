#!/bin/bash
# Сверка live↔bt 05.10.2026 (агент 07): докачка свечей на ВПС2 для всех dry-ботов (ВПС1 21–40, ВПС3 bot41).
set -u
B=/root/freqtrade-ai; A=$B/audit1005; IMG=freqtrade-ai-freqtrade-freqai:latest
cd $A || exit 1
python3 - <<'PY'
import json
c = json.load(open("bot25/config_live.json"))
for k in ["api_server", "telegram", "db_url", "initial_state", "freqai", "macross"]:
    c.pop(k, None)
json.dump(c, open("dl_config.json", "w"), indent=1)
PY
P1="XMR AAVE XRP ETH SUI DOT BCH SOL ATOM OP 1000SHIB EGLD BTC XLM ADA AVAX DASH BNB IOTA LTC 1INCH ZEC ARPA BAND DOGE ENJ FIL HBAR LINK NEAR POL QTUM TAO TRX UNI"
P2="BNB DASH IOTA XLM ETH LTC AVAX DOT SOL 1INCH ZEC 1000SHIB AAVE ADA ARPA ATOM BAND BCH BTC DOGE EGLD ENJ FIL HBAR LINK NEAR OP POL QTUM SUI TAO TRX UNI XMR XRP"
P4="ETH OP XLM XRP ADA AVAX DASH ATOM"
pp() { for p in $1; do printf "%s/USDT:USDT " $p; done; }
run() {  # $1 tf, $2 pairs, $3 timerange
  docker run --rm --dns 1.1.1.1 -v $B/data:/freqtrade/user_data/data -v $A/dl_config.json:/cfg.json:ro $IMG \
    download-data --config /cfg.json --trading-mode futures --timeframes $1 --timerange $3 --pairs $(pp "$2") 2>&1 | grep -vE "━|Downloading" | tail -4
}
echo "=== dl start $(date -u +%T)"
run 4h "$P4" 20250101-
run 2h "$P2" 20240901-
run 1h "$P1" 20250101-
echo "=== dl done $(date -u +%T)"
touch $A/dl.done
