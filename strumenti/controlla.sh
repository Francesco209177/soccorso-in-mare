#!/bin/bash
# Costruisce index.html e controlla sintassi e nomi (mancanti o doppi). La prima volta: (cd strumenti && npm install)
cd "$(dirname "$0")/.." && python3 src/build.py || exit 1
python3 - <<'P'
h=open('index.html',encoding='utf-8').read();i=h.index('<script type="module">')+22
open('strumenti/pagina.mjs','w',encoding='utf-8').write(h[i:h.index('</script>',i)])
P
cd strumenti && node --check pagina.mjs && echo 'sintassi ok'
[ -d node_modules/eslint ] || { echo "nomi non controllati: manca eslint (npm install in strumenti/)"; exit 0; }
npx eslint pagina.mjs -f json | python3 -c "
import json,sys
m=[x for x in json.load(sys.stdin)[0]['messages'] if not any(k in x['message'] for k in(\"'fail'\",\"'location'\",\"'sottoM'\"))]
print('nomi ok' if not m else '\n'.join(f\"{x['ruleId']} {x['message'][:110]} riga {x['line']}\" for x in m));sys.exit(1 if m else 0)"
