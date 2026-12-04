.PHONY: test report clean all

test:
	python -m pytest

clean:
	python -c "import shutil; shutil.rmtree('allure-results', ignore_errors=True); shutil.rmtree('allure-report', ignore_errors=True)"

report:
	npx allure@3 generate allure-results
	npx allure@3 open allure-report

all:
	$(MAKE) clean
	-$(MAKE) test
	$(MAKE) report