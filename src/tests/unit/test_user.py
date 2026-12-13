
import uuid


async def test_register(client):
 response = await client.post("/users/register", json=
                              {"username":"lalala",
                               "name": "lalala",
                               "surname":'sdfsadfasdf',
                               "address":"pushkina",
                               "password":"12123242345"})
 api = response.json()["jwt"]
 assert response.status_code == 200
 assert type(api) == str

