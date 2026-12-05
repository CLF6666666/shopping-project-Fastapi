import pytest

@pytest.mark.asyncio
async def test_create_orders_success(client,
                                    auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("api/v1/orders",
                             headers=auth_headers,
                             json = {'goods_id': resp1.json()['id'],
                                     'sale': 1})
    assert resp2.status_code == 201



@pytest.mark.asyncio
async def test_create_orders_exceed_stock(client,
                                          auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    total_sale = 20
    resp2 = await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': total_sale})
    assert resp2.status_code == 400
    assert resp2.json()['msg'] == f"库存不足：该商品累计销量 {total_sale} 件，超过库存 {resp1.json()['quantity']} 件"

@pytest.mark.asyncio
async def test_create_orders_parameter_error(client,
                                       auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("/api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': -1})
    assert resp2.status_code == 422

@pytest.mark.asyncio
async def test_read_orders(client,
                          auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
    resp2 = await client.get("/api/v1/orders",
                             headers=auth_headers)
    assert resp2.status_code == 200
    assert resp2.json()[0]['goods_id'] == resp1.json()['id']

@pytest.mark.asyncio
async def test_read_order_success(client,
                          auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("api/v1/orders",
                      headers=auth_headers,
                      json={'goods_id': resp1.json()['id'],
                            'sale': 1})
    resp3 = await client.get(f"/api/v1/orders/{resp2.json()['id']}",
                             headers=auth_headers)
    assert resp3.status_code == 200
    assert resp3.json()['goods_id'] == resp1.json()['id']

@pytest.mark.asyncio
async def test_read_order_fail(client,
                               auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
    resp3 = await client.get(f"/api/v1/orders/{resp2.json()['id']+1}",
                             headers=auth_headers)
    assert resp3.status_code == 404
    assert resp3.json()['msg'] == '订单不存在'


@pytest.mark.asyncio
async def test_update_order_success(client,
                           auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
    resp3 = await client.put(f"/api/v1/orders/{resp2.json()['id']}",
                             headers=auth_headers,
                             json = {'completed': True})
    assert resp3.status_code == 200
    assert resp3.json()['sale'] == resp2.json()['sale']
    assert resp3.json()['completed'] != resp2.json()['completed']

@pytest.mark.asyncio
async def test_update_order_exceed_stock(client,
                                         auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
    resp3 = await client.put(f"/api/v1/orders/{resp2.json()['id']}",
                             headers=auth_headers,
                             json={'sale':20})
    assert resp3.status_code == 400

@pytest.mark.asyncio
async def test_delete_order(client,
                            auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
    resp3 = await client.delete(f"/api/v1/orders/{resp2.json()['id']}",
                                headers=auth_headers)
    resp4 = await client.get(f"/api/v1/orders/{resp2.json()['id']}",
                             headers=auth_headers)
    assert resp3.status_code == 204
    assert resp4.status_code == 404
    assert resp4.json()['msg'] == '订单不存在'


@pytest.mark.asyncio
async def test_cannot_see_others(client,
                                 auth_headers):
    await client.post("api/v1/auth/register",
                      json={'customer_name': 'wan',
                            'email': '20@qq.com',
                            'password': '123456'})
    resp = await client.post("api/v1/auth/login",
                             data={'username': 'wan',
                                   'password': '123456'})
    other_headers = {'Authorization': f'Bearer {resp.json()["access_token"]}'}
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    await client.post("api/v1/orders",
                              headers=auth_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1})
    resp2 = await client.get("/api/v1/orders",
                             headers=auth_headers)
    resp3 = await client.get("/api/v1/orders",
                             headers=other_headers)
    assert resp2.json()[0]['goods_id'] == resp1.json()['id']
    assert resp3.json() == []

