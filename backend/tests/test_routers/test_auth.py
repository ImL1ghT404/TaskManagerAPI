import pytest
import pytest_asyncio
import uuid

from httpx import AsyncClient, ASGITransport
from main import app


@pytest_asyncio.fixture
async def create_user():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:
        await ac.post(
            "/registration",
            json={
                "username": "nikto",
                "email": "nikto@gmail.com",
                "password": "password123"
            }
        )


@pytest.mark.asyncio
async def test_register_success():
    unique_id = uuid.uuid4().hex[:6]

    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:

        response = await ac.post(
            "/registration",
            json={
                "username": f"user_{unique_id}",
                "email": f"{unique_id}@gmail.com",
                "password": "password123"
            }
        )

    assert response.status_code == 201
    assert "successfully registered" in response.json()["message"]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "username,email,password",
    [
        ("", "user@gmail.com", "password123"),
        ("ab", "user@gmail.com", "password123"),
        ("user", "", "password123"),
        ("user", "invalid-email", "password123"),
        ("user", "user@gmail.com", ""),
        ("user", "user@gmail.com", "1234567"),
        ("<script>xyz", "user@gmail.com", "password123"),
    ]
)
async def test_register_validation(username, email, password):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:

        response = await ac.post(
            "/registration",
            json={
                "username": username,
                "email": email,
                "password": password
            }
        )

    assert response.status_code == 422, response.json()


@pytest.mark.asyncio
@pytest.mark.usefixtures("create_user")
@pytest.mark.parametrize(
    "username,email,password",
    [
        ("nikto", "another@gmail.com", "password123"),
        ("anotheruser", "nikto@gmail.com", "password123"),
    ]
)
async def test_register_duplicate(username, email, password):
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test"
    ) as ac:

        response = await ac.post(
            "/registration",
            json={
                "username": username,
                "email": email,
                "password": password
            }
        )

    assert response.status_code == 409