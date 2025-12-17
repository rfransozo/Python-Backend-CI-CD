"""Tests for example API endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_items_empty(client: AsyncClient) -> None:
    """Test listing items when empty."""
    response = await client.get("/api/v1/example/")

    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.asyncio
async def test_create_item(client: AsyncClient) -> None:
    """Test creating a new item."""
    item_data = {
        "name": "Test Item",
        "description": "A test item",
        "price": 19.99,
    }
    response = await client.post("/api/v1/example/", json=item_data)

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == item_data["name"]
    assert data["description"] == item_data["description"]
    assert data["price"] == item_data["price"]
    assert "id" in data


@pytest.mark.asyncio
async def test_get_item(client: AsyncClient) -> None:
    """Test getting a specific item."""
    # First create an item
    item_data = {
        "name": "Get Test Item",
        "description": "Item for get test",
        "price": 29.99,
    }
    create_response = await client.post("/api/v1/example/", json=item_data)
    created_item = create_response.json()

    # Then get it
    response = await client.get(f"/api/v1/example/{created_item['id']}")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == created_item["id"]
    assert data["name"] == item_data["name"]


@pytest.mark.asyncio
async def test_get_item_not_found(client: AsyncClient) -> None:
    """Test getting a non-existent item."""
    response = await client.get("/api/v1/example/99999")

    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


@pytest.mark.asyncio
async def test_delete_item(client: AsyncClient) -> None:
    """Test deleting an item."""
    # First create an item
    item_data = {
        "name": "Delete Test Item",
        "description": "Item to be deleted",
        "price": 9.99,
    }
    create_response = await client.post("/api/v1/example/", json=item_data)
    created_item = create_response.json()

    # Then delete it
    response = await client.delete(f"/api/v1/example/{created_item['id']}")
    assert response.status_code == 204

    # Verify it's gone
    get_response = await client.get(f"/api/v1/example/{created_item['id']}")
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_delete_item_not_found(client: AsyncClient) -> None:
    """Test deleting a non-existent item."""
    response = await client.delete("/api/v1/example/99999")

    assert response.status_code == 404


@pytest.mark.asyncio
async def test_create_item_validation_error(client: AsyncClient) -> None:
    """Test creating item with invalid data."""
    item_data = {
        "name": "",  # Invalid: empty name
        "price": -10,  # Invalid: negative price
    }
    response = await client.post("/api/v1/example/", json=item_data)

    assert response.status_code == 422  # Validation error

