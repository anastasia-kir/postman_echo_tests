import requests

BASE_URL = "https://postman-echo.com"

# Тест 1: Проверяем статус код GET-запроса
def test_get_status_code():
    response = requests.get(f"{BASE_URL}/get")
    assert response.status_code == 200

# Тест 2: Проверяем GET-запрос с параметром
def test_get_query_param():
    params = {"foo": "bar"}
    response = requests.get(f"{BASE_URL}/get", params=params)
    data = response.json()
    assert data["args"]["foo"] == "bar"

# Тест 3: Проверяем статус код POST-запроса
def test_post_status_code():
    response = requests.post(f"{BASE_URL}/post", data={"key": "value"})
    assert response.status_code == 200

# Тест 4: Проверяем тело POST-запроса
def test_post_body():
    payload = {"username": "test", "password": "123"}
    response = requests.post(f"{BASE_URL}/post", data=payload)
    data = response.json()
    assert data["form"]["username"] == "test"
    assert data["form"]["password"] == "123"

# Тест 5: Проверяем переданные заголовки
def test_headers():
    headers = {"X-Test-Header": "myvalue"}
    response = requests.get(f"{BASE_URL}/get", headers=headers)
    data = response.json()
    assert data["headers"]["x-test-header"] == "myvalue"

# Тест 6: Проверяем GET-запрос с несколькими параметрами
def test_multiple_query_params():
    params = {"param1": "value1", "param2": "value2"}
    response = requests.get(f"{BASE_URL}/get", params=params)
    data = response.json()
    assert data["args"]["param1"] == "value1"
    assert data["args"]["param2"] == "value2"

# Тест 7: Проверяем POST-запрос с пустыми данными
def test_post_empty_data():
    response = requests.post(f"{BASE_URL}/post", data={})
    data = response.json()
    assert data["form"] == {}

# Тест 8: Проверяем, что несуществующий параметр отсутствует
def test_get_nonexistent_param():
    response = requests.get(f"{BASE_URL}/get")
    data = response.json()
    assert "nonexistent" not in data["args"]

# Тест 9: Проверяем, что метод запроса действительно POST
def test_method_echo():
    response = requests.post(f"{BASE_URL}/post")
    assert response.request.method == "POST"

# Тест 10: Проверяем, что сервер возвращает правильно URL
def test_url_echo():
    response = requests.get(f"{BASE_URL}/get?test=123")
    data = response.json()
    assert data["url"] == f"{BASE_URL}/get?test=123"
