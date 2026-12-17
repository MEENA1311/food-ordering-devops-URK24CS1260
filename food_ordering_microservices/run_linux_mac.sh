#!/bin/bash
python -m pip install -r gateway/requirements.txt
for s in user catalog order payment delivery; do
  (cd services/$s && python -m pip install -r requirements.txt && python app.py) &
done
sleep 3
(cd gateway && python app.py)
