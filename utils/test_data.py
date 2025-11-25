import pytest


TEST_PAGES = [
    pytest.param("Главная", "", id="Главная"),
    pytest.param("Проекты", "projects", id="Проекты"),
    pytest.param("Компания", "company", id="Компания"),
    pytest.param("Направления", "fields", id="Направления"),
    pytest.param("Карьера", "job", id="Карьера"),
    pytest.param("Блог", "blog", id="Блог"),
    pytest.param("Контакты", "contacts", id="Контакты")
]