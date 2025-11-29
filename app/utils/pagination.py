from typing import List, Optional
from fastapi import Query
from pydantic import BaseModel

# -----------------------------
# Pagination Parameters
# -----------------------------
def paginate_params(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=100, description="Number of items per page")
):
    skip = (page - 1) * limit
    return {"skip": skip, "limit": limit, "page": page}

# -----------------------------
# Pagination Response Model
# -----------------------------
class PaginatedResponse(BaseModel):
    total: int
    page: int
    limit: int
    items: List
