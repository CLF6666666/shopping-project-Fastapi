import pytest
import allure


@allure.feature('商品管理')
class TestGoods:
    @pytest.mark.asyncio
    @allure.story('新增商品')
    @allure.title('新增商品成功返回201和id')
    async def test_add_goods_success(self, client):
        with allure.step('新增一个商品'):
            resp = await client.post('/api/v1/goods',
                                     json={'name': '可乐',
                                           'price': 3.0,
                                           'quantity': 1,
                                           'store_id': 1})
        assert resp.status_code == 201
        assert resp.json()['id']

    @pytest.mark.asyncio
    @allure.story('新增商品')
    @allure.title('新增商品数量不合法返回422')
    async def test_add_goods_parameter_fail(self, client):
        with allure.step('新增一个数量为负数的商品'):
            resp = await client.post('/api/v1/goods',
                                     json={'name': '可乐',
                                           'price': 3.0,
                                           'quantity': -1,
                                           'store_id': 1})
        assert resp.status_code == 422

    @pytest.mark.asyncio
    @allure.story('查询商品')
    @allure.title('根据id查询商品成功返回200')
    async def test_get_goods_success(self, client):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('根据商品id查询'):
            resp2 = await client.get(f'/api/v1/goods/{resp1.json()["id"]}')
        assert resp2.status_code == 200
        assert resp2.json()['name'] == '可乐'

    @pytest.mark.asyncio
    @allure.story('查询商品')
    @allure.title('查询不存在的商品返回404')
    async def test_get_goods_fail(self, client):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('查询不存在的商品id'):
            x = resp1.json()["id"] + 1
            resp2 = await client.get(f'/api/v1/goods/{x}')
        assert resp2.status_code == 404
        assert resp2.json()['msg'] == '商品不存在'

    @pytest.mark.asyncio
    @allure.story('修改商品')
    @allure.title('修改商品价格成功返回200')
    async def test_update_goods_success(self, client):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('修改商品价格'):
            resp2 = await client.put(f'/api/v1/goods/{resp1.json()["id"]}',
                                     json={'price': 3.5})
        assert resp2.status_code == 200
        assert resp2.json()['name'] == '可乐'
        assert resp2.json()['price'] == 3.5
        assert resp2.json()['store_id'] == resp1.json()['store_id']

    @pytest.mark.asyncio
    @allure.story('修改商品')
    @allure.title('修改不存在的商品返回404')
    async def test_update_goods_fail(self, client):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('修改不存在的商品'):
            x = resp1.json()["id"] + 1
            resp2 = await client.put(f'/api/v1/goods/{x}',
                                     json={'price': 3.5})
        assert resp2.status_code == 404
        assert resp2.json()['msg'] == '商品不存在'

    @pytest.mark.asyncio
    @allure.story('删除商品')
    @allure.title('删除商品成功返回204且查询为404')
    async def test_delete_goods_success(self, client):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('删除商品'):
            resp2 = await client.delete(f'/api/v1/goods/{resp1.json()["id"]}')
        with allure.step('再次查询该商品'):
            resp3 = await client.get(f'/api/v1/goods/{resp1.json()["id"]}')
        assert resp2.status_code == 204
        assert resp3.status_code == 404
