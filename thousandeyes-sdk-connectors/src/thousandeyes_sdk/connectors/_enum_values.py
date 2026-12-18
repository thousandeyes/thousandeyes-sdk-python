from enum import Enum
from typing import Any


def enum_values(value: Any) -> Any:
    """Replace enum members by their values, also inside lists, tuples and dicts.

    Nothing else is changed: nulls, secrets, datetimes and other objects are returned as they are.
    """
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, list):
        return [enum_values(item) for item in value]
    if isinstance(value, tuple):
        return tuple(enum_values(item) for item in value)
    if isinstance(value, dict):
        return {enum_values(key): enum_values(item) for key, item in value.items()}
    return value
