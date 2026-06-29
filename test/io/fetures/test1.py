import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from bio.io.features import Features

f = Features(name='gene', location='1..1000')
print(f)

f.add('organism', 'Homo sapiens')
f.add('gene', 'BRCA1')
print(f)