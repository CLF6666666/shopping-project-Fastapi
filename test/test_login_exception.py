import pytest
from datetime import datetime, timedelta, timezone
import jwt
import allure
from app.config import settings


@allure.feature('登录异常测试')
class TestLoginException:
    @pytest.mark.asyncio
    @allure.story('未登录下单')
    @allure.title('未登录直接下单返回401')
    async def test_not_login(self, client, auth_headers):
        with allure.step('创建一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('不带token下单'):
            resp2 = await client.post("/api/v1/orders",
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        assert resp2.status_code == 401
        assert resp2.json()['msg'] == 'Not authenticated'

    @pytest.mark.asyncio
    @allure.story('伪造签名密钥')
    @allure.title('假密钥签发的token应返回401')
    async def test_login_secret_key_protection(self, client):
        with allure.step('伪造一个密钥得到假token'):
            expire_time = datetime.now(timezone.utc) + timedelta(minutes=15)
            token_base = {'sub': 'chen', 'exp': expire_time}
            fake_security_key = "agwuwdwuvddgqwquwduclfjgclfnsniai"
            token = jwt.encode(token_base.copy(), fake_security_key,
                               algorithm=settings.algorithm)
            fake_headers = {'Authorization': f'Bearer {token}'}
        with allure.step('创建一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('用假token下单'):
            resp2 = await client.post("/api/v1/orders",
                                      headers=fake_headers,
                                      json={'goods_id': resp1.json()['id'],
                                            'sale': 1})
        assert resp2.status_code == 401
        assert resp2.json()['msg'] == '无效登录凭证'

    @pytest.mark.asyncio
    @allure.story('token过期')
    @allure.title('token过期应返回401')
    async def test_login_token_expire(self, client):
        with allure.step('创建一个过期的token'):
            expire_time = datetime.now(timezone.utc) - timedelta(seconds=1)
            token_base = {'sub': 'chen', 'exp': expire_time}
            token = jwt.encode(token_base.copy(), settings.secret_key,
                               algorithm=settings.algorithm)
            fake_headers = {'Authorization': f'Bearer {token}'}
        with allure.step('创建一个商品'):
            resp1 = await client.post('/api/v1/goods',
                                      json={'name': '可乐',
                                            'price': 3.0,
                                            'quantity': 1,
                                            'store_id': 1})
        with allure.step('用过期token下单'):
            resp = await client.post("/api/v1/orders",
                                     headers=fake_headers,
                                     json={'goods_id': resp1.json()['id'],
                                           'sale': 1})
        assert resp.status_code == 401
        assert resp.json()['msg'] == '无效登录凭证'
