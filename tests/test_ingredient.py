import pytest
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE
from praktikum.ingredient import Ingredient

class TestIngredient:

    def test_get_name_success(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'Sauce', 50)
        assert ingredient.get_name() == 'Sauce'

    def test_get_price_success(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'Sauce', 50)
        assert ingredient.get_price() == 50

    @pytest.mark.parametrize(
        'ingredient_type, expected_type',
        [
            (INGREDIENT_TYPE_FILLING, "FILLING"),
            (INGREDIENT_TYPE_SAUCE, "SAUCE")
        ]
    )
    def test_get_type_success(self, ingredient_type, expected_type):
        ingredient = Ingredient(ingredient_type, 'Sauce', 50)
        assert ingredient.get_type() == expected_type