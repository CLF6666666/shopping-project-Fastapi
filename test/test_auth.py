import pytest
import allure

@allure.feature("注册登录")
class Testauth:
    @pytest.mark.asyncio
    @allure.story('注册成功')
    @allure.title('注册成功返回201并且响应体中无hashed_password')
    async def test_register_success(self,client):
        with allure.step('注册一个用户'):
            resp = await client.post("/api/v1/auth/register",
                              json = {'customer_name':'chen',
                                      'email':'2397@qq.com',
                                      'password':'123456'})
        assert resp.status_code == 201
        assert 'hashed_password' not in resp.json()

    @pytest.mark.asyncio
    @allure.story('注册失败')
    @allure.title('注册时用户名或邮箱重复返回400')
    async def test_register_duplicate(self,client):
        with allure.step('注册一个用户'):
            await client.post("/api/v1/auth/register",
                              json={'customer_name': 'chen',
                                    'email': '2397@qq.com',
                                    'password': '123456'})
        with allure.step('输入一个已存在用户名的请求'):
            resp1 = await client.post("/api/v1/auth/register",
                                     json={'customer_name': 'chen',
                                           'email': '23@qq.com',
                                           'password': '123456'})
        with allure.step('输入一个已存在邮箱的请求'):
            resp2 = await client.post("/api/v1/auth/register",
                                     json={'customer_name': 'wan',
                                           'email': '2397@qq.com',
                                           'password': '123456'})
        assert resp1.status_code == resp2.status_code == 400
        assert resp1.json()['msg'] == resp2.json()['msg'] == "用户名或邮箱重复"

    @pytest.mark.asyncio
    @allure.story('注册失败')
    @allure.title('注册时用户所填邮箱格式错误返回422')
    async def test_register_email_format(self,client):
        with allure.step('创建一个邮箱格式错误的请求'):
            resp = await client.post("/api/v1/auth/register",
                                     json={'customer_name': 'wan',
                                           'email': '2397',
                                           'password': '123456'})
        assert resp.status_code == 422

    @pytest.mark.asyncio
    @allure.story('登录成功')
    @allure.title('登录成功返回200')
    async def test_login_success(self,client):
        with allure.step('注册一个用户'):
            await client.post("/api/v1/auth/register",
                              json={'customer_name': 'chen',
                                    'email': '2397@qq.com',
                                    'password': '123456'})
        with allure.step('用刚才注册的用户的信息登录'):
            resp = await client.post("/api/v1/auth/login",
                                     data = {'username': 'chen',
                                             'password': '123456'})
        assert resp.status_code == 200

    @pytest.mark.asyncio
    @allure.story('登录失败')
    @allure.title('用户名或密码错误返回401')
    async def test_login_failed(self,client):
        with allure.step('注册一个用户'):
            await client.post("/api/v1/auth/register",
                              json={'customer_name': 'chen',
                                    'email': '2397@qq.com',
                                    'password': '123456'})
        with allure.step('用与刚才注册的用户不同的信息登录'):
            resp1 = await client.post("/api/v1/auth/login",
                                      data = {'username': 'wan',
                                              'password': '123456'})
            resp2 = await client.post("/api/v1/auth/login",
                                      data = {'username': 'chen',
                                              'password': '1234'})
        assert resp1.status_code == resp2.status_code == 401
        assert resp1.json()['msg'] == resp2.json()['msg'] == "用户名或密码错误"


    @pytest.mark.asyncio
    @allure.story('登录失败')
    @allure.title('登录信息未填完整返回422')
    async def test_login_input_empty(self,client):
        with allure.step('注册一个用户'):
            await client.post("/api/v1/auth/register",
                              json={'customer_name': 'chen',
                                    'email': '2397@qq.com',
                                    'password': '123456'})
        with allure.step('登录信息填空'):
            resp = await client.post("/api/v1/auth/login",
                                     data = {'username': '',
                                             'password': ''})
        assert resp.status_code == 422





