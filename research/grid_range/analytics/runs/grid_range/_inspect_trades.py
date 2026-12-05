"""Служебное: структура экспорта сделок и ордеров в zip freqtrade (поля стопа, ордера ног)."""
import sys, zipfile, json
import pandas as pd
zf = zipfile.ZipFile(sys.argv[1])
main = [n for n in zf.namelist() if n.endswith('.json') and not n.endswith('_config.json') and not n.endswith('.meta.json')][0]
s = json.loads(zf.read(main))['strategy']['GridRangeBaseline']
tr = pd.DataFrame(s['trades'])
print('колонки:', [c for c in tr.columns if 'stop' in c or 'order' in c or 'entries' in c or 'exits' in c or 'stake' in c])
t = tr.iloc[0]
print('ордеров первой сделки:', len(t['orders']), 'ключи ордера:', list(t['orders'][0].keys()))
multi = tr[tr['orders'].apply(len) > 2].head(4)
for i, t in pd.concat([tr.head(3), multi]).iterrows():
    print(t['pair'], 'short' if t['is_short'] else 'long', t['open_date'][:16], t['close_date'][:16], t['exit_reason'], round(t['profit_abs'], 2),
          'init', t.get('initial_stop_loss_abs'), 'stop', t.get('stop_loss_abs'), 'stake', t.get('stake_amount'), t.get('max_stake_amount'))
    for o in t['orders']:
        print('     ', o['ft_order_side'], o.get('order_filled_date', '')[:16] if o.get('order_filled_date') else o.get('order_date', '')[:16], o['safe_price'], 'filled', o.get('filled'), 'cost', o.get('cost'), 'tag', o.get('ft_order_tag'))
