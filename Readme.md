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
	pytest

report:
	allure serve allure-results

clean:
	rm -rf allure-results .pytest_cache
``` 