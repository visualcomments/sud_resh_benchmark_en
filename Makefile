.PHONY: install download-data reproduce test lint

install:
	pip install -e .

download-data:
	python data/scripts/download_hf_datasets.py

reproduce:
	bash experiments/paper_results/run_all.sh

test:
	pytest -q

lint:
	python -m compileall src
