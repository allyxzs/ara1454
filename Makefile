.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1454 demo
grafico:
	./bin/ara1454 grafico assets/grafico.svg
serve:
	./bin/ara1454 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1454 grafico /tmp/ara1454-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1454-grafico-check.svg
	./bin/ara1454 demo > /dev/null
	./bin/ara1454 atlas exemplo/mundos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
