import pytest

from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE



#фикстура для создания булки
@pytest.fixture
def mock_bun():
    mock = Mock()
    mock_bun.name = 'Булка'
    mock_bun.price = 200
    return mock_bun


#фикстура для добавления булки с ингридиентами
@pytest.fixture
def burger_with_bun_and_ingredients():
    burger = Burger()
    bun = Bun("Purple bun", 50)
    burger.set_buns(bun)
    burger.add_ingredient(INGREDIENT_TYPE_FILLING)
    burger.add_ingredient(INGREDIENT_TYPE_SAUCE)
    return burger


