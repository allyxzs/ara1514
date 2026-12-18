.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1514 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1514 demo
grafico:
	./bin/ara1514 grafico assets/grafico.svg
serve:
	./bin/ara1514 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1514 grafico /tmp/ara1514-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1514-grafico-check.svg
	./bin/ara1514 demo > /dev/null
	./bin/ara1514 audit exemplo/tarifas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
