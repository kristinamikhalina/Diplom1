import pytest
from praktikum.database import Database


class TestDatabase:

    def test_available_buns(self):
        database = Database()
        bun_names = ('black bun','white bun', 'red bun')
        bun_prices = (100, 200, 300)
        assert all(bun.name in bun_names and bun.price in bun_prices for bun in database.available_buns())


    def test_available_ingredients(self):
        database = Database()
        ingredient_names = ("hot sauce", "sour cream", "chili sauce", "cutlet", "dinosaur", "sausage")
        ingredient_prices = (100, 200, 300, 100, 200, 300)
        assert all(bun.name in ingredient_names and bun.price in ingredient_prices for bun in database.available_ingredients())
