from httpx2 import AsyncClient
import pytest
async def create_post(body:str, async_client:AsyncClient)-> dict:
    response = await async_client.post("/post", json={'body':body})
    return response.json()


async def create_comment(body:str,post_id:int, async_client:AsyncClient)-> dict:
    response = await async_client.post("/comment", json={'body':body, 'post_id':post_id})
    return response.json()


@pytest.fixture()
async def created_post(async_client: AsyncClient):
    '''
    Whenever this test scripts gets run,this fixture check whether async_client function available.
    If not then look for configtest.py presents in the current directory, if not 
    checks in the parent directory and that async_client will get automatically inserted.
    This is called dependencies Injection. pytest did this for us.
    '''

    return await create_post(body='Test post', async_client=async_client)

@pytest.fixture()
async def created_comment(async_client: AsyncClient , created_post:dict):
    '''
    Here create_post function and AsyncClient are dependency injection
    '''

    return await create_comment(body='Test comment',post_id=created_post['id'], async_client=async_client)

@pytest.mark.anyio
async def test_create_post(async_client: AsyncClient):

    body='Test post'
    response=await async_client.post("/post",json={'body':body})

    assert response.status_code ==201

    assert {'id':0, 'body': body}.items() <= response.json().items()

@pytest.mark.anyio
async def test_create_post_missing(async_client: AsyncClient):

    response=await async_client.post("/post",json={})

    assert response.status_code == 422


@pytest.mark.anyio
async def test_get_all_posts(async_client: AsyncClient, created_post: dict):
    response = await async_client.get('/post')

    assert response.status_code == 200
    assert response.json() == [created_post]


@pytest.mark.anyio
async def test_create_comment(async_client: AsyncClient, created_comment):

    body='Test comment'
    response=await async_client.post("/comment",json={'body':body, 'post_id':0})

    assert response.status_code ==201

    assert {'body': body, 'post_id':0}.items() <= response.json().items()


@pytest.mark.anyio
async def test_get_comments_on_post(
    async_client:AsyncClient, created_post:dict, created_comment:dict
):
    response=await async_client.get(f"/post/{created_post['id']}/comment")

    assert response.status_code == 200
    assert response.json() == [created_comment]


@pytest.mark.anyio
async def test_get_comments_on_post_empty(
    async_client:AsyncClient, created_post:dict
):
    response=await async_client.get(f"/post/{created_post['id']}/comment")

    assert response.status_code == 200
    assert response.json() == []

@pytest.mark.anyio
async def test_get_post_with_comments(
    async_client:AsyncClient, created_post:dict, created_comment:dict
):
    response= await async_client.get(f"/post/{created_post['id']}")

    assert response.status_code == 200
    assert response.json() == {"post":created_post, "comments": [created_comment]}


@pytest.mark.anyio
async def test_get_missing_post_with_comments(
    async_client:AsyncClient
):
    response= await async_client.get("/post/2")
    assert response.status_code ==404


# pyest -v = List the detailed error of why that test failed with data
# pytest --fixtures = List the available fixtures (Build-In fixtures also shown)
# pytest --fixtures-per-test = List the available fixtures per test scripts



