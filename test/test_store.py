import pytest


@pytest.mark.asyncio
async def test_add_stores_success(client):
    resp = await client.post('api/v1/stores',
                             json = {'name': '乐购',
                                     'address': '广东',
                                     'phone': '12345678912'})
    assert resp.status_code == 201

@pytest.mark.asyncio
async def test_add_stores_fail(client):
    resp = await client.post('api/v1/stores',
                             json = {'name': '乐购',
                                     'address': '广东',
                                     'phone': '123'})
    assert resp.status_code == 422

@pytest.mark.asyncio
async def test_get_store_success(client):
    resp1 = await client.post('api/v1/stores',
                             json={'name': '乐购',
                                   'address': '广东',
                                   'phone': '12345678912'})
    resp2 = await client.get(f'api/v1/stores/{resp1.json()["id"]}')
    assert resp2.status_code == 200
    assert resp2.json()['name'] == '乐购'

@pytest.mark.asyncio
async def test_get_store_fail(client):
    resp1 = await client.post('api/v1/stores',
                              json={'name': '乐购',
                                    'address': '广东',
                                    'phone': '12345678912'})
    x = resp1.json()['id'] + 1
    resp2 = await client.get(f'api/v1/stores/{x}')
    assert resp2.status_code == 404
    assert resp2.json()['msg'] == "店铺不存在"

@pytest.mark.asyncio
async def test_read_store_goods_success(client):
    resp1 = await client.post('api/v1/stores',
                              json={'name': '乐购',
                                    'address': '广东',
                                    'phone': '12345678912'})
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
    resp2 = await client.get(f'api/v1/stores/{resp1.json()["id"]}/goods')
    assert resp2.status_code == 200
    assert resp2.json()[0]['name'] == '可乐'
    assert resp2.json()[1]['name'] == '雪碧'

@pytest.mark.asyncio
async def test_read_store_goods_empty(client):
    resp1 = await client.post('api/v1/stores',
                              json={'name': '乐购',
                                    'address': '广东',
                                    'phone': '12345678912'})
    await client.post('/api/v1/goods',
                      json={'name': '可乐',
                            'price': 3.0,
                            'quantity': 1,
                            'store_id': resp1.json()['id']+1})
    resp2 = await client.get(f'api/v1/stores/{resp1.json()["id"]}/goods')
    assert resp2.status_code == 200
    assert resp2.json() == []


@pytest.mark.asyncio
async def test_update_store_success(client):
    resp1 = await client.post('api/v1/stores',
                              json={'name': '乐购',
                                    'address': '广东',
                                    'phone': '12345678912'})
    resp2 = await client.put(f'api/v1/stores/{resp1.json()["id"]}',
                             json = {'address':'江西'})
    assert resp2.status_code == 200
    assert resp2.json()['name'] == '乐购'
    assert resp2.json()['address'] == '江西'

@pytest.mark.asyncio
async def test_delete_store_success(client):
    resp1 = await client.post('api/v1/stores',
                              json={'name': '乐购',
                                    'address': '广东',
                                    'phone': '12345678912'})
    resp2 = await client.delete(f'api/v1/stores/{resp1.json()["id"]}')
    resp3 = await client.get(f'api/v1/stores/{resp1.json()["id"]}')
    assert resp2.status_code == 204
    assert resp3.status_code == 404



