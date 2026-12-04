from datetime import datetime, timedelta, timezone

import pytest

from thousandeyes_sdk.core.datetime_utils import format_datetime


@pytest.mark.parametrize("value, expected", [
    (datetime(2026, 12, 1, 10, 0, 0, tzinfo=timezone.utc), "2026-12-01T10:00:00Z"),
    (datetime(2026, 12, 1, 10, 0, 0, 123456, tzinfo=timezone.utc), "2026-12-01T10:00:00.123456Z"),
    (datetime(2026, 12, 1, 15, 30, 0, tzinfo=timezone(timedelta(hours=5, minutes=30))), "2026-12-01T10:00:00Z"),
    (datetime(2026, 12, 1, 23, 30, 0, tzinfo=timezone(timedelta(hours=-5))), "2026-12-02T04:30:00Z"),
    (datetime(2026, 12, 1, 10, 0, 0), "2026-12-01T10:00:00"),
])
def test_format_datetime(value, expected):
    assert format_datetime(value) == expected


def test_format_datetime_never_writes_a_numeric_offset_for_aware_values():
    for hours in (0, 5.5, -3, 9):
        value = datetime(2026, 12, 1, 10, 0, 0, tzinfo=timezone(timedelta(hours=hours)))
        result = format_datetime(value)
        assert "+" not in result
        assert result.endswith("Z")
