import pytest
import allure


@allure.feature('店铺管理')
class TestStore:
    @pytest.mark.asyncio
    @allure.story('新增店铺')
    @allure.title('新增店铺成功返回201')
    async def test_add_stores_success(self, client):
        with allure.step('新增一个店铺'):
            resp = await client.post('api/v1/stores',
                                     json={'name': '乐购',
                                           'address': '广东',
                                           'phone': '12345678912'})
        assert resp.status_code == 201

    @pytest.mark.asyncio
    @allure.story('新增店铺')
    @allure.title('手机号格式错误返回422')
    async def test_add_stores_fail(self, client):
        with allure.step('新增一个手机号不合法的店铺'):
            resp = await client.post('api/v1/stores',
                                     json={'name': '乐购',
                                           'address': '广东',
                                           'phone': '123'})
        assert resp.status_code == 422

    @pytest.mark.asyncio
    @allure.story('查询店铺')
    @allure.title('根据id查询店铺成功返回200')
    async def test_get_store_success(self, client):
        with allure.step('新增一个店铺'):
            resp1 = await client.post('api/v1/stores',
                                      json={'name': '乐购',
                                            'address': '广东',
                                            'phone': '12345678912'})
        with allure.step('根据店铺id查询'):
            resp2 = await client.get(f'api/v1/stores/{resp1.json()["id"]}')
        assert resp2.status_code == 200
        assert resp2.json()['name'] == '乐购'

    @pytest.mark.asyncio
    @allure.story('查询店铺')
    @allure.title('查询不存在的店铺返回404')
    async def test_get_store_fail(self, client):
        with allure.step('新增一个店铺'):
            resp1 = await client.post('api/v1/stores',
                                      json={'name': '乐购',
                                            'address': '广东',
                                            'phone': '12345678912'})
        with allure.step('查询不存在的店铺id'):
            x = resp1.json()['id'] + 1
            resp2 = await client.get(f'api/v1/stores/{x}')
        assert resp2.status_code == 404
        assert resp2.json()['msg'] == "店铺不存在"

    @pytest.mark.asyncio
    @allure.story('查询店铺商品')
    @allure.title('查询店铺下的商品列表成功')
    async def test_read_store_goods_success(self, client):
        with allure.step('新增一个店铺'):
            resp1 = await client.post('api/v1/stores',
                                      json={'name': '乐购',
                                            'address': '广东',
                                            'phone': '12345678912'})
        with allure.step('给该店铺新增两个商品'):
            await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': resp1.json()['id']})
            await client.post('/api/v1/goods',
                              json={'name': '雪碧',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': resp1.json()['id']})
        with allure.step('查询店铺下的商品'):
            resp2 = await client.get(f'api/v1/stores/{resp1.json()["id"]}/goods')
        assert resp2.status_code == 200
        assert resp2.json()[0]['name'] == '可乐'
        assert resp2.json()[1]['name'] == '雪碧'

    @pytest.mark.asyncio
    @allure.story('查询店铺商品')
    @allure.title('店铺无商品时返回空列表')
    async def test_read_store_goods_empty(self, client):
        with allure.step('新增一个店铺'):
            resp1 = await client.post('api/v1/stores',
                                      json={'name': '乐购',
                                            'address': '广东',
                                            'phone': '12345678912'})
        with allure.step('给其他店铺新增商品'):
            await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': resp1.json()['id'] + 1})
        with allure.step('查询该店铺下的商品'):
            resp2 = await client.get(f'api/v1/stores/{resp1.json()["id"]}/goods')
        assert resp2.status_code == 200
        assert resp2.json() == []

    @pytest.mark.asyncio
    @allure.story('修改店铺')
    @allure.title('修改店铺地址成功返回200')
    async def test_update_store_success(self, client):
        with allure.step('新增一个店铺'):
            resp1 = await client.post('api/v1/stores',
                                      json={'name': '乐购',
                                            'address': '广东',
                                            'phone': '12345678912'})
        with allure.step('修改店铺地址'):
            resp2 = await client.put(f'api/v1/stores/{resp1.json()["id"]}',
                                     json={'address': '江西'})
        assert resp2.status_code == 200
        assert resp2.json()['name'] == '乐购'
        assert resp2.json()['address'] == '江西'

    @pytest.mark.asyncio
    @allure.story('删除店铺')
    @allure.title('删除店铺成功返回204且查询为404')
    async def test_delete_store_success(self, client):
        with allure.step('新增一个店铺'):
            resp1 = await client.post('api/v1/stores',
                                      json={'name': '乐购',
                                            'address': '广东',
                                            'phone': '12345678912'})
        with allure.step('删除店铺'):
            resp2 = await client.delete(f'api/v1/stores/{resp1.json()["id"]}')
        with allure.step('再次查询该店铺'):
            resp3 = await client.get(f'api/v1/stores/{resp1.json()["id"]}')
        assert resp2.status_code == 204
        assert resp3.status_code == 404
