import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from main import app


@pytest_asyncio.fixture
async def auth_cookies():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.post("/login", json={
            "username": "nikto",
            "password": "nikto123"
        })
        return dict(response.cookies)


# --- Створення проекту ---

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "name, status_code",
    [
        ("q", 422),
        ("qqqqq", 200),
        ("qqqqqqqq", 200),
        ("", 422),
        (1, 422),
        ("SELECT * FROM users;", 422),
    ]
)
async def test_create_project(auth_cookies, name, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.post(
            "/projects",
            json={"name": name},
            cookies=auth_cookies
        )
        assert response.status_code == status_code


# --- Отримання всіх проектів ---

@pytest.mark.asyncio
async def test_get_projects(auth_cookies):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.get(
            "/projects",
            cookies=auth_cookies
        )
        assert response.status_code == 200


# --- Отримання одного проекту ---

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "project_id, status_code",
    [
        (-10, 422),
        (0, 422),
        ("q", 422),
        (999, 404),  # валідний ID але проекту немає
    ]
)
async def test_get_project(auth_cookies, project_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.get(
            f"/projects/{project_id}",
            cookies=auth_cookies
        )
        assert response.status_code == status_code


# --- Видалення проекту ---

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "project_id, status_code",
    [
        (-1, 422),
        (0, 422),
        ("Q", 422),
        ("qqqqqqqqq", 422),
        ("SELECT * FROM users;", 422),
    ]
)
async def test_delete_project(auth_cookies, project_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.delete(
            "/projects",
            params={"project_id": project_id},
            cookies=auth_cookies
        )
        assert response.status_code == status_code


# --- Оновлення проекту ---

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "project_id, name, members, status_code",
    [
        (-1, "validname", [], 422),
        (0, "validname", [], 422),
        (999, "q", [], 422),
        (999, "validname", [], 404),
    ]
)
async def test_update_project(auth_cookies, project_id, name, members, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.patch(
            "/projects",
            params={"project_id": project_id},
            json={"name": name, "members": members},
            cookies=auth_cookies
        )
        assert response.status_code == status_code


# --- Отримання задач проекту ---

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "project_id, status_code",
    [
        (-10, 400),
        (0, 400),
        ("q", 422),
        (999, 404),
    ]
)
async def test_get_project_tasks(auth_cookies, project_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.get(
            f"/projects/{project_id}/tasks",
            cookies=auth_cookies
        )
        assert response.status_code == status_code


# --- Отримання однієї задачі ---

@pytest.mark.asyncio
@pytest.mark.parametrize(
    "project_id, task_id, status_code",
    [
        (-10, 1, 422),
        (0, 1, 422),
        (1, -1, 422),
        (1, 0, 422),
        (999, 999, 404),
    ]
)
async def test_get_project_task(auth_cookies, project_id, task_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        response = await ac.get(
            f"/projects/{project_id}/tasks/{task_id}",
            cookies=auth_cookies
        )
        assert response.status_code == status_code
