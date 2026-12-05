import pytest
from datetime import datetime, timedelta,timezone
import jwt
from app.config import settings


@pytest.mark.asyncio
async def test_not_login(client,
                        auth_headers):
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("/api/v1/orders",
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1}
                              )
    assert resp2.status_code == 401
    assert resp2.json()['msg'] == 'Not authenticated'

@pytest.mark.asyncio
async def test_login_secret_key_protection(client):
    expire_time = datetime.now(timezone.utc) + timedelta(minutes = 15)
    token_base = {'sub': 'chen',
                  'exp': expire_time}
    fake_security_key = "agwuwdwuvddgqwquwduclfjgclfnsniai"
    token = jwt.encode(token_base.copy(), fake_security_key, algorithm=settings.algorithm)
    fake_headers = {'Authorization': f'Bearer {token}'}
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp2 = await client.post("/api/v1/orders",
                              headers= fake_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1}
                              )
    assert resp2.status_code == 401
    assert resp2.json()['msg'] == '无效登录凭证'

@pytest.mark.asyncio
async def test_login_token_expire(client):
    expire_time = datetime.now(timezone.utc) - timedelta(seconds = 1)
    token_base = {'sub':'chen',
                  'exp': expire_time}
    token = jwt.encode(token_base.copy(),settings.secret_key,algorithm=settings.algorithm)
    fake_headers = {'Authorization': f'Bearer {token}'}
    resp1 = await client.post('/api/v1/goods',
                              json={'name': '可乐',
                                    'price': 3.0,
                                    'quantity': 1,
                                    'store_id': 1})
    resp = await client.post("/api/v1/orders",
                              headers=fake_headers,
                              json={'goods_id': resp1.json()['id'],
                                    'sale': 1}
                              )
    assert resp.status_code == 401
    assert resp.json()['msg'] == '无效登录凭证'


