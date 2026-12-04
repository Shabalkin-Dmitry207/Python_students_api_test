# Students API Test Framework

## 🛠 Требования (Prerequisites)
Для запуска тестов и генерации отчетов необходимо:
- Python 3.9+
- Java 8+ (JDK)
- Allure Commandline (версия 2.20+)

*Примечание: Убедитесь, что переменная `JAVA_HOME` настроена в вашей системе, а `allure` добавлен в PATH.*

## 🚀 Установка
1. Клонируйте репозиторий.
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   
## Для удобства управления отчетами использую скрипт Makefile по необходимости нужно тоже уставновить make на oc.

### Список команд:

``` Makefile 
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
``` 