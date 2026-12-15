from typing import Any


def serialize_request_value(value: Any) -> Any:
    """Remove read-only fields from generated models before core serializes a request."""
    to_request_value = getattr(value, "_to_request_value", None)
    if callable(to_request_value):
        return serialize_request_value(to_request_value())
    if isinstance(value, dict):
        return {key: serialize_request_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [serialize_request_value(item) for item in value]
    if isinstance(value, tuple):
        return tuple(serialize_request_value(item) for item in value)
    return value
