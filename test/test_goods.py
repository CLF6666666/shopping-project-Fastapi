import pytest

@pytest.mark.asyncio
async def test_add_goods_success(client):
    resp = await client.post('/api/v1/goods',
                             json = {'name':'可乐',
                                     'price':3.0,
                                     'quantity':1,
                                     'store_id':1})
    assert resp.status_code == 201
    assert resp.json()['id']

@pytest.mark.asyncio
async def test_add_goods_parameter_fail(client):
    resp = await client.post('/api/v1/goods',
                             json={'name': '可乐',
                                   'price': 3.0,
                                   'quantity': -1,
                                   'store_id': 1})
    assert resp.status_code == 422

@pytest.mark.asyncio
async def test_get_goods_success(client):
    resp1 = await client.post('/api/v1/goods',
                             json={'name': '可乐',
                                   'price': 3.0,
                                   'quantity': 1,
                                   'store_id': 1})
    resp2 = await client.get(f'/api/v1/goods/{resp1.json()["id"]}')
    assert resp2.status_code == 200
    assert resp2.json()['name'] == '可乐'

@pytest.mark.asyncio
async def test_get_goods_fail(client):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    x = resp1.json()["id"] + 1
    resp2 = await client.get(f'/api/v1/goods/{x}')
    assert resp2.status_code == 404
    assert resp2.json()['msg'] == '商品不存在'

@pytest.mark.asyncio
async def test_update_goods_success(client):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.put(f'/api/v1/goods/{resp1.json()["id"]}',
                             json = {'price': 3.5})
    assert resp2.status_code == 200
    assert resp2.json()['name'] == '可乐'
    assert resp2.json()['price'] == 3.5
    assert resp2.json()['store_id'] == resp1.json()['store_id']

@pytest.mark.asyncio
async def test_update_goods_fail(client):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    x = resp1.json()["id"] + 1
    resp2 = await client.put(f'/api/v1/goods/{x}',
                             json = {'price': 3.5})
    assert resp2.status_code == 404
    assert resp2.json()['msg'] == '商品不存在'

@pytest.mark.asyncio
async def test_delete_goods_success(client):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.delete(f'/api/v1/goods/{resp1.json()["id"]}')
    resp3 = await client.get(f'/api/v1/goods/{resp1.json()["id"]}')
    assert resp2.status_code == 204
    assert resp3.status_code == 404








