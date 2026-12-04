# Баг-репорты Students API

## Окружение

- Стенд: http://194.87.126.16
- Документация: http://194.87.126.16/apidocs
- ОС: Windows
- Инструменты: Python, Pytest, Requests, Allure, Postman
- Дата тестирования: 04.12.2026

## Результаты прогона

Из 19 проверок в Allure прошли 12. Две упали при чтении и обновлении созданного студента (BUG-001 и BUG-002). Ещё пять проверок ожидают отклонения значений, для которых в коллекции Postman не предусмотрена валидация (BUG-005–007).

BUG-003, BUG-004 и IMP-001 — рекомендации по HTTP-кодам. Они основаны на тех же запросах и не добавляют отдельных падений к результатам прогона.

В примерах приведены ID из логов. При каждом запуске фикстура создаёт новую запись.

---

## BUG-001. Первый GET-запрос по ID после создания студента возвращает Student not found

| Параметр | Значение |
|---|---|
| Статус | Open |
| Серьёзность | Major |
| Приоритет | High |
| Компонент | Students API |
| Метод | GET |
| Endpoint | `/student/{student_id}` |

### Воспроизведение в автотесте

`tests/test_students.py::test_get_student_by_id`

Фикстура `created_student` создаёт студента через POST и передаёт в тест объект из ответа. Тест сразу запрашивает студента по полученному ID. Проверка `assert body["status"] == 1` завершается с ошибкой `assert 0 == 1`.

В отдельном диагностическом прогоне GET выполнили дважды до очистки данных. Ниже приведены ответы из этого прогона.

### Ожидаемый результат

При первом запросе API возвращает HTTP 200 OK,
статус операции 1 и данные созданного студента,
соответствующие переданным при создании.

### Фактический результат

После успешного создания студента первый GET-запрос
возвращает сообщение об отсутствии записи.



**Ответ POST /student**

```json
{
    "message": "Student created successfully",
    "status": 1,
    "student": {
        "email": "anthony92@example.org",
        "gender": "female",
        "id": 1983,
        "name": "Robert Ray",
        "phone_no": "+79733476795",
        "status": 1
    }
}
```

**Первый GET /student/1983**

```json
{
    "message": "Student not found",
    "status": 0
}
```

**Повторный GET /student/1983**

```json
{
    "status": 1,
    "student": {
        "email": "anthony92@example.org",
        "gender": "female",
        "id": 1983,
        "name": "Robert Ray",
        "phone_no": "+79733476795",
        "status": 1
    }
}
```

### Влияние

Сразу после создания клиент может показать пользователю, что студент отсутствует. В диагностическом прогоне повторный запрос вернул запись с тем же ID. Фикстура вызвала DELETE после обоих запросов.

---

## BUG-002. Первый PUT-запрос после создания студента возвращает ошибку Student not found

| Параметр | Значение |
|---|---|
| Статус | Open |
| Серьёзность | Major |
| Приоритет | High |
| Компонент | Students API |
| Метод | PUT |
| Endpoint | `/student/{student_id}` |

### Воспроизведение в автотесте

`tests/test_students.py::test_update_student`

Фикстура `created_student` получила от POST ответ со статусом операции `1` и ID `1973`. Тест изменил имя студента и отправил PUT по этому ID.

**PUT /student/1973**

```json
{
    "name": "Ivan Petrov",
    "email": "hansenjoshua@example.org",
    "gender": "male",
    "status": 1
}
```

### Ожидаемый результат

PUT возвращает HTTP 200, `status: 1` и данные студента с обновлённым именем. Последующий GET подтверждает изменение.

### Фактический результат

Сервер вернул HTTP 200. Проверка `assert body["status"] == 1` упала до сравнения полей и контрольного GET.

```json
{
    "message": "Student not found, student not updated",
    "status": 0
}
```

### Влияние

Клиент получает сообщение об отсутствии студента по ID, который только что вернул POST.

### Дополнительная информация

При отдельной проверке в Postman повторный PUT для ID `1978` вернул `Student updated successfully`. В этом ответе `student.status` имел строковое значение `"1"`. Для проверки типа поля нужен исходный запрос из того же прогона.

---

## BUG-003. GET по ID возвращает HTTP 200 вместе с сообщением Student not found

| Параметр | Значение |
|---|---|
| Статус | Рекомендация |
| Приоритет | Medium |
| Тип | API Design |
| Метод | GET |
| Endpoint | `/student/{student_id}` |

### Наблюдение в автотесте

В `tests/test_students.py::test_get_student_by_id` проверка HTTP 200 прошла, а проверка статуса операции завершилась ошибкой. Подробности прогона приведены в BUG-001.

### Фактический результат

Сервер возвращает HTTP 200 OK.

```json
{
    "message": "Student not found",
    "status": 0
}
```

### Рекомендация

Если студент действительно отсутствует, для GET стоит согласовать HTTP 404 и описать его в Swagger. Сейчас клиент определяет ошибку только по телу ответа.

### Обоснование

- [RFC 9110 — 200 OK](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1)
- [RFC 9110 — 404 Not Found](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.5)

---

## BUG-004. PUT возвращает HTTP 200 при неуспешном обновлении студента

| Параметр | Значение |
|---|---|
| Статус | Рекомендация |
| Приоритет | Medium |
| Тип | API Design |
| Метод | PUT |
| Endpoint | `/student/{student_id}` |

### Наблюдение в автотесте

В `tests/test_students.py::test_update_student` проверка HTTP 200 прошла, а проверка статуса операции завершилась ошибкой. Подробности прогона приведены в BUG-002.

### Фактический результат

Сервер возвращает HTTP 200 OK.

```json
{
    "message": "Student not found, student not updated",
    "status": 0
}
```

### Рекомендация

Если студент действительно отсутствует, для PUT, который поддерживает только обновление существующей записи, стоит согласовать HTTP 404 и описать его в Swagger. Сейчас клиент определяет ошибку только по телу ответа.

### Обоснование

- [RFC 9110 — PUT](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.4)
- [RFC 9110 — 200 OK](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1)
- [RFC 9110 — 404 Not Found](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.5)

---

## IMP-001. Использование HTTP 200 вместо HTTP 201 при создании студента

| Параметр | Значение |
|---|---|
| Статус | Open |
| Приоритет | Low |
| Тип | Improvement |
| Метод | POST |
| Endpoint | `/student` |

### Связанный автотест

`tests/test_students.py::test_create_student`

### Рекомендуемый результат

Сервер возвращает HTTP 201 Created и заголовок Location
с адресом созданного ресурса.

Пример:

```http
HTTP/1.1 201 Created
Location: /student/1983
```

### Фактический результат

Сервер возвращает HTTP 200 OK и данные созданного студента.

### Обоснование

RFC 9110 рекомендует использовать HTTP 201 Created,
если результатом выполнения POST-запроса является
создание нового ресурса.

Текущее поведение соответствует Swagger, однако рекомендуется
пересмотреть контракт API с учётом семантики HTTP.

- [RFC 9110 — POST](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.3)
- [RFC 9110 — 201 Created](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.2)

---

## BUG-005. POST принимает имя с цифрами

| Параметр | Значение |
|---|---|
| Статус | Требует уточнения |
| Тип | Предложение по валидации |
| Компонент | Students API |
| Метод | POST |
| Endpoint | `/student` |

### Воспроизведение в автотесте

Тест копирует данные из `student_data`, меняет только `name` и отправляет POST. В Allure упал один случай.

- `tests/test_students_negative.py::test_create_student_with_invalid_field[name-7894ffs65]`

### Ожидание автотеста

Для значения `"7894ffs65"` тест ожидает HTTP-код ниже 500, `status: 0` и наличие поля `message`.

### Фактический результат

Сервер сообщил об успешном создании студента. В примере для `name="7894ffs65"` API вернул HTTP 200 и `status: 1`.

```json
{
    "message": "Student created successfully",
    "status": 1,
    "student": {
        "email": "anthony92@example.org",
        "gender": "female",
        "id": 1990,
        "name": "7894ffs65",
        "phone_no": "+79733476795",
        "status": 1
    }
}
```

### Дополнительная информация

Проверка с пустой строкой в поле `name` прошла. Нужно уточнить, какие символы допустимы в имени. В описании коллекции Postman указано, что валидация `name` не предусмотрена. Ожидание автотеста требует согласования.

---

## BUG-006. POST принимает пустой email и строку без @

| Параметр | Значение |
|---|---|
| Статус | Требует уточнения |
| Тип | Предложение по валидации |
| Компонент | Students API |
| Метод | POST |
| Endpoint | `/student` |

### Воспроизведение в автотесте

Тест копирует данные из `student_data`, меняет только `email` и отправляет POST. В Allure упали оба случая.

- `tests/test_students_negative.py::test_create_student_with_invalid_field[email-sdhfncvx]`
- `tests/test_students_negative.py::test_create_student_with_invalid_field[email-]`

### Ожидание автотеста

Для значений `"sdhfncvx"` и `""` тест ожидает HTTP-код ниже 500, `status: 0` и наличие поля `message`.

### Фактический результат

Сервер сообщил об успешном создании студента. В примере для `email="sdhfncvx"` API вернул HTTP 200 и `status: 1`.

```json
{
    "message": "Student created successfully",
    "status": 1,
    "student": {
        "email": "sdhfncvx",
        "gender": "female",
        "id": 1991,
        "name": "Robert Ray",
        "phone_no": "+79733476795",
        "status": 1
    }
}
```

### Дополнительная информация

При отсутствии ключа `email` сервер отклонил запрос. Нужно уточнить, допускается ли пустая строка и какой формат адреса требуется. В описании коллекции Postman указано, что валидация `email` не предусмотрена. Ожидание автотеста требует согласования.

---

## BUG-007. POST принимает буквы и три цифры в поле phone_no

| Параметр | Значение |
|---|---|
| Статус | Требует уточнения |
| Тип | Предложение по валидации |
| Компонент | Students API |
| Метод | POST |
| Endpoint | `/student` |

### Воспроизведение в автотесте

Тест копирует данные из `student_data`, меняет только `phone_no` и отправляет POST. В Allure упали оба случая.

- `tests/test_students_negative.py::test_create_student_with_invalid_field[phone_no-dsdsdsddsd]`
- `tests/test_students_negative.py::test_create_student_with_invalid_field[phone_no-123]`

### Ожидание автотеста

Для значений `"dsdsdsddsd"` и `"123"` тест ожидает HTTP-код ниже 500, `status: 0` и наличие поля `message`.

### Фактический результат

Сервер сообщил об успешном создании студента. В примере для `phone_no="dsdsdsddsd"` API вернул HTTP 200 и `status: 1`.

```json
{
    "message": "Student created successfully",
    "status": 1,
    "student": {
        "email": "anthony92@example.org",
        "gender": "female",
        "id": 1992,
        "name": "Robert Ray",
        "phone_no": "dsdsdsddsd",
        "status": 1
    }
}
```

### Дополнительная информация

При отсутствии ключа `phone_no` сервер отклонил запрос. Нужно согласовать допустимые символы и длину номера. В описании коллекции Postman указано, что валидация `phone_no` не предусмотрена. Ожидание автотеста требует согласования.

---
