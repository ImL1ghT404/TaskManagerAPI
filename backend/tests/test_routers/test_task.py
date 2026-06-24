import pytest
from httpx import AsyncClient, ASGITransport
from main import app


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


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "header, content, project_id, status_code",
    [
        ("Mainstream", "Walking", None, 200),
        ("Buy groceries", "Milk, eggs, bread", 5, 200),
        ("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA", "Max header length", 6, 200),
        ("", "Walking", None, 422),
        ("Mainstream", "", None, 422),
        ("", "", None, 422),
        (None, "Walking", None, 422),
        ("Mainstream", None, None, 422),
        ("Task", "Content", -1, 400),
        ("Task", "Content", 0, 400),
        ("Task", "Content", 99999, 404),
        ("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA", "Content", None, 200),
        ("Header", "CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCc", None, 200),
        ("  ", "Walking", None, 422),
        ("Mainstream", "  ", None, 422),
        ("A", "B", None, 422),
    ],
)
async def test_create_task(header, content, project_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        cookies = await auth_cookies()
        response = await ac.post(
            "/tasks",
            json={
                "header": header,
                "content": content,
                "project_id": project_id
            },
            cookies=cookies
        )
        assert response.status_code == status_code


@pytest.mark.asyncio
async def test_get_tasks():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        cookies = await auth_cookies()
        response = await ac.get(
            "/tasks",
            cookies=cookies
        )
        assert response.status_code == 200


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "task_id, status_code",
    [
        (-1, 400),
        (0, 400),
        ("abc", 422),
        (99999, 404),
    ],
)
async def test_delete_tasks(task_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        cookies = await auth_cookies()
        response = await ac.delete(
            "/tasks",
            params={"task_id": task_id},
            cookies=cookies
        )
        assert response.status_code == status_code


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "task_id, status_code",
    [
        (-1, 400),
        (0, 400),
        ("abc", 422),
        (99999, 404),
    ],
)
async def test_get_task(task_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        cookies = await auth_cookies()
        response = await ac.get(
            f"/tasks/{task_id}",
            cookies=cookies
        )
        assert response.status_code == status_code


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "task_id, header, content, project_id, status_code",
    [
        (-1, "Valid header", "Valid content", None, 400),
        (0, "Valid header", "Valid content", None, 400),
        ("abc", "Valid header", "Valid content", None, 422),
        (99999, "Valid header", "Valid content", None, 404),
        (99999, "", "Valid content", None, 422),
        (99999, "Valid header", "", None, 422),
        (99999, "  ", "Valid content", None, 422),
        (99999, "Valid header", "  ", None, 422),
        (99999, "A", "Valid content", None, 422),
    ],
)
async def test_update_task(task_id, header, content, project_id, status_code):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        cookies = await auth_cookies()
        response = await ac.patch(
            f"/tasks/{task_id}",
            json={
                "header": header,
                "content": content,
                "project_id": project_id
            },
            cookies=cookies
        )
        assert response.status_code == status_code