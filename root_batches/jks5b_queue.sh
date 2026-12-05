#!/bin/bash
while [ ! -f /root/freqtrade-ai/runs/jks4b/done.flag ]; do sleep 30; done
bash /root/freqtrade-ai/jks5b.sh
