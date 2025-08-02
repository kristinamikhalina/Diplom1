from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from conftest import burger_with_bun_and_ingredients
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from praktikum.burger import Burger


class TestBurger:

    def test_set_buns(self, mock_bun):
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun.name == 'Булка' and burger.bun.price == 200


    @pytest.mark.parametrize(
        'ingredient, expected_type',
        [
            ([INGREDIENT_TYPE_FILLING], ["FILLING"]),
            ([INGREDIENT_TYPE_SAUCE], ["SAUCE"]),
            ([INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE], ["FILLING", "SAUCE"]),
        ]
    )
    def test_add_ingredient(self, ingredient, expected_type):
        burger = Burger()
        for ingredient_type in ingredient:
            ingredient = Ingredient(ingredient_type, name="Сыр", price=15)
            burger.add_ingredient(ingredient)
        actual_types = [ingredient.type for ingredient in burger.ingredients]
        assert actual_types == expected_type


    def test_remove_ingredient(self, burger_with_bun_and_ingredients):
        burger = burger_with_bun_and_ingredients
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1

    def test_move_ingredient(self, burger_with_bun_and_ingredients):
        burger = burger_with_bun_and_ingredients
        burger.move_ingredient(1, 0)
        assert burger.ingredients == [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING]


    def test_get_burger_price(self):
        bun_mock = Mock()
        ingredient_mock = Mock()
        bun_mock.get_price.return_value = 150
        ingredient_mock.get_price.return_value = 50
        burger = Burger()
        burger.bun = bun_mock
        burger.ingredients = [ingredient_mock]
        assert burger.get_price() == 350


    def test_get_receipt(self):
        burger = Burger()
        bun = Bun('Purple bun', 150)
        burger.set_buns(bun)
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "sauсe", 40)
        burger.add_ingredient(ingredient)
        receipt = burger.get_receipt()
        expected_receipt = (
            "(==== Purple bun ====)\n"
            "= sauce sauсe =\n"
            "(==== Purple bun ====)\n"
            "\n"
            "Price: 340"
        )
        assert receipt == expected_receipt