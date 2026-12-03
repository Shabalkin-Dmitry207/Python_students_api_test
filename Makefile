.PHONY: test report clean

test:
	pytest

report:
	allure serve allure-results

clean:
	rm -rf allure-results .pytest_cache