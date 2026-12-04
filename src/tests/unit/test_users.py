async def test_echo(client):
    response = await client.post(
        "/users/register",
        json={
            "username": "str",
            "name": "str",
            "surname": "str",
            "address": "str",
            "password": "str",
        },
    )
    assert response.status_code == 200
