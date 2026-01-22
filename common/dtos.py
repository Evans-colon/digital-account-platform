from pydantic import BaseModel
from typing import TypeVar, Generic, Optional, Any, List

T = TypeVar("T")

class BaseDTO(BaseModel):
    """
    Base class for all Data Transfer Objects.
    Ensures strict type validation and decoupling from Django ORM.
    """
    pass

class ServiceResult(BaseDTO, Generic[T]):
    """
    Standard return type for Service/Orchestration layer.
    Encapsulates success/failure and data/errors.
    """
    success: bool
    data: Optional[T] = None
    errors: Optional[List[str]] = None

    @classmethod
    def ok(cls, data: T) -> "ServiceResult[T]":
        return cls(success=True, data=data)

    @classmethod
    def fail(cls, errors: List[str]) -> "ServiceResult[T]":
        return cls(success=False, errors=errors)
