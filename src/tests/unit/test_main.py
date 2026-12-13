import pytest

import src.main

async def test_echo(client):
 response = await client.get("/echo")
 assert response.status_code == 200
 
