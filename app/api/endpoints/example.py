"""Example endpoint to demonstrate API structure."""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field


router = APIRouter()


class ItemCreate(BaseModel):
    """Schema for creating a new item."""

    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    description: str | None = Field(
        None, max_length=500, description="Item description"
    )
    price: float = Field(..., gt=0, description="Item price")


class ItemResponse(BaseModel):
    """Schema for item response."""

    id: int
    name: str
    description: str | None
    price: float


# In-memory storage for demonstration
_items: dict[int, ItemResponse] = {}
_counter: int = 0


@router.get("/", response_model=list[ItemResponse])
async def list_items() -> list[ItemResponse]:
    """List all items.

    Returns:
        list[ItemResponse]: List of all items.
    """
    return list(_items.values())


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(item_id: int) -> ItemResponse:
    """Get a specific item by ID.

    Args:
        item_id: The item ID.

    Returns:
        ItemResponse: The requested item.

    Raises:
        HTTPException: If item not found.
    """
    if item_id not in _items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )
    return _items[item_id]


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> ItemResponse:
    """Create a new item.

    Args:
        item: The item data.

    Returns:
        ItemResponse: The created item.
    """
    global _counter  # noqa: PLW0603
    _counter += 1
    new_item = ItemResponse(
        id=_counter,
        name=item.name,
        description=item.description,
        price=item.price,
    )
    _items[_counter] = new_item
    return new_item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int) -> None:
    """Delete an item.

    Args:
        item_id: The item ID.

    Raises:
        HTTPException: If item not found.
    """
    if item_id not in _items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found",
        )
    del _items[item_id]
