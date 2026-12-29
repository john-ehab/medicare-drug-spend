.PHONY: all data sql charts test

PY ?= python3

all: data sql charts test

data:
	$(PY) data/download_data.py

sql:
	$(PY) src/run_sql.py

charts:
	$(PY) src/charts.py

test:
	$(PY) -m pytest -q
