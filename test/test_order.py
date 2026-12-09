import pytest
import allure


@allure.feature('订单管理')
class TestOrder:
    @pytest.mark.asyncio
    @allure.story('创建订单')
    @allure.title('创建订单成功返回201')
    async def test_create_orders_success(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        assert resp2.status_code == 201

    @pytest.mark.asyncio
    @allure.story('创建订单')
    @allure.title('下单数量超过库存返回400')
    async def test_create_orders_exceed_stock(self, client, auth_headers):
        with allure.step('新增一个库存为1的商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单数量超过库存'):
            total_sale = 20
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': total_sale})
        assert resp2.status_code == 400
        assert resp2.json()['msg'] == f"库存不足：该商品累计销量 {total_sale} 件，超过库存 {resp1.json()['quantity']} 件"

    @pytest.mark.asyncio
    @allure.story('创建订单')
    @allure.title('下单数量为负数返回422')
    async def test_create_orders_parameter_error(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单数量为负数'):
            resp2 = await client.post("/api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': -1})
        assert resp2.status_code == 422

    @pytest.mark.asyncio
    @allure.story('查询订单')
    @allure.title('查询当前用户订单列表成功')
    async def test_read_orders(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
        with allure.step('查询当前用户的订单列表'):
            resp2 = await client.get("/api/v1/orders",
                                     headers=auth_headers)
        assert resp2.status_code == 200
        assert resp2.json()[0]['goods_id'] == resp1.json()['id']

    @pytest.mark.asyncio
    @allure.story('查询订单')
    @allure.title('根据id查询订单成功返回200')
    async def test_read_order_success(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        with allure.step('根据订单id查询'):
            resp3 = await client.get(f"/api/v1/orders/{resp2.json()['id']}",
                                     headers=auth_headers)
        assert resp3.status_code == 200
        assert resp3.json()['goods_id'] == resp1.json()['id']

    @pytest.mark.asyncio
    @allure.story('查询订单')
    @allure.title('查询不存在的订单返回404')
    async def test_read_order_fail(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        with allure.step('查询不存在的订单id'):
            resp3 = await client.get(f"/api/v1/orders/{resp2.json()['id'] + 1}",
                                     headers=auth_headers)
        assert resp3.status_code == 404
        assert resp3.json()['msg'] == '订单不存在'

    @pytest.mark.asyncio
    @allure.story('修改订单')
    @allure.title('修改订单完成状态成功返回200')
    async def test_update_order_success(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        with allure.step('修改订单完成状态'):
            resp3 = await client.put(f"/api/v1/orders/{resp2.json()['id']}",
                                     headers=auth_headers,
                                     json={'completed': True})
        assert resp3.status_code == 200
        assert resp3.json()['sale'] == resp2.json()['sale']
        assert resp3.json()['completed'] != resp2.json()['completed']

    @pytest.mark.asyncio
    @allure.story('修改订单')
    @allure.title('修改订单数量超过库存返回400')
    async def test_update_order_exceed_stock(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        with allure.step('修改订单数量超过库存'):
            resp3 = await client.put(f"/api/v1/orders/{resp2.json()['id']}",
                                     headers=auth_headers,
                                     json={'sale': 20})
        assert resp3.status_code == 400

    @pytest.mark.asyncio
    @allure.story('删除订单')
    @allure.title('删除订单成功返回204且查询为404')
    async def test_delete_order(self, client, auth_headers):
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('下单购买该商品'):
            resp2 = await client.post("api/v1/orders",
                                      headers=auth_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        with allure.step('删除订单'):
            resp3 = await client.delete(f"/api/v1/orders/{resp2.json()['id']}",
                                        headers=auth_headers)
        with allure.step('再次查询该订单'):
            resp4 = await client.get(f"/api/v1/orders/{resp2.json()['id']}",
                                     headers=auth_headers)
        assert resp3.status_code == 204
        assert resp4.status_code == 404
        assert resp4.json()['msg'] == '订单不存在'

    @pytest.mark.asyncio
    @allure.story('权限隔离')
    @allure.title('用户不能看到其他用户的订单')
    async def test_cannot_see_others(self, client, auth_headers):
        with allure.step('注册并登录另一个用户'):
            await client.post("api/v1/auth/register",
                              json={'customer_name': 'wan',
                                    'email': '20@qq.com',
                                    'password': '123456'})
            resp = await client.post("api/v1/auth/login",
                                     data={'username': 'wan',
                                           'password': '123456'})
            other_headers = {'Authorization': f'Bearer {resp.json()["access_token"]}'}
        with allure.step('新增一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('用第一个用户下单'):
            await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
        with allure.step('两个用户分别查询订单列表'):
            resp2 = await client.get("/api/v1/orders",
                                     headers=auth_headers)
            resp3 = await client.get("/api/v1/orders",
                                     headers=other_headers)
        assert resp2.json()[0]['goods_id'] == resp1.json()['id']
        assert resp3.json() == []
