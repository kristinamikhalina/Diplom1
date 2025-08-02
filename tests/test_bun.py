from praktikum.bun import Bun

class TestBun:

    def test_get_name_success(self):
        bun = Bun('Круассан', 100)
        assert bun.get_name() == 'Круассан'

    def test_get_price_success(self):
        bun = Bun('Круассан', 100)
        assert  bun.get_price() == 100