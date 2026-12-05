import pytest


@pytest.mark.asyncio
async def test_register_success(client):
    resp = await client.post("/api/v1/auth/register",
                      json = {'customer_name':'chen',
                              'email':'2397@qq.com',
                              'password':'123456'})
    assert resp.status_code == 201
    assert 'hashed_password' not in resp.json()

@pytest.mark.asyncio
async def test_register_duplicate(client):
    await client.post("/api/v1/auth/register",
                      json={'customer_name': 'chen',
                            'email': '2397@qq.com',
                            'password': '123456'})
    resp1 = await client.post("/api/v1/auth/register",
                             json={'customer_name': 'chen',
                                   'email': '23@qq.com',
                                   'password': '123456'})
    resp2 = await client.post("/api/v1/auth/register",
                             json={'customer_name': 'wan',
                                   'email': '2397@qq.com',
                                   'password': '123456'})
    assert resp1.status_code == resp2.status_code == 400
    assert resp1.json()['msg'] == resp2.json()['msg'] == "用户名或邮箱重复"

@pytest.mark.asyncio
async def test_register_email_format(client):
    resp = await client.post("/api/v1/auth/register",
                      json={'customer_name': 'wan',
                            'email': '2397',
                            'password': '123456'})
    assert resp.status_code == 422

@pytest.mark.asyncio
async def test_login_success(client):
    await client.post("/api/v1/auth/register",
                      json={'customer_name': 'chen',
                            'email': '2397@qq.com',
                            'password': '123456'})
    resp = await client.post("/api/v1/auth/login",
                             data = {'username': 'chen',
                                     'password': '123456'})
    assert resp.status_code == 200

@pytest.mark.asyncio
async def test_login_failed(client):
    await client.post("/api/v1/auth/register",
                      json={'customer_name': 'chen',
                            'email': '2397@qq.com',
                            'password': '123456'})
    resp1 = await client.post("/api/v1/auth/login",
                              data = {'username': 'wan',
                                      'password': '123456'})
    resp2 = await client.post("/api/v1/auth/login",
                              data = {'username': 'chen',
                                      'password': '1234'})
    assert resp1.status_code == resp2.status_code == 401
    assert resp1.json()['msg'] == resp2.json()['msg'] == "用户名或密码错误"


@pytest.mark.asyncio
async def test_login_input_empty(client):
    await client.post("/api/v1/auth/register",
                      json={'customer_name': 'chen',
                            'email': '2397@qq.com',
                            'password': '123456'})
    resp = await client.post("/api/v1/auth/login",
                             data = {'username': '',
                                     'password': ''})
    assert resp.status_code == 422





