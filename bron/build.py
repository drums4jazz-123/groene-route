# Bouwt index.html uit app.src.html en het routeprofiel groen.brf.
# Gebruik: python3 bron/build.py  (vanuit de hoofdmap van de repository)
import json, os
here = os.path.dirname(os.path.abspath(__file__))
prof = open(os.path.join(here, 'groen.brf'), encoding='utf-8').read()
prof = '\n'.join(l for l in prof.split('\n') if not l.strip().startswith('#'))
src = open(os.path.join(here, 'app.src.html'), encoding='utf-8').read()
assert '/*PROFILE*/""' in src
out = src.replace('/*PROFILE*/""', json.dumps(prof))
open(os.path.join(here, '..', 'index.html'), 'w', encoding='utf-8').write(out)
print('index.html gebouwd,', len(out), 'tekens')
