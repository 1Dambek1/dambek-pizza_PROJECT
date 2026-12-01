async def test_echo(client):
  response = await client.get("/echo")
  assert response.status_code == 200
  assert response.json() == True

