from datetime import datetime, timedelta, timezone, tzinfo

import pytest

from thousandeyes_sdk.core.datetime_utils import format_datetime


class _NoOffset(tzinfo):
    """A tzinfo that cannot supply an offset, which makes the datetime naive."""

    def utcoffset(self, dt):
        return None

    def dst(self, dt):
        return None

    def tzname(self, dt):
        return None


@pytest.mark.parametrize("value, expected", [
    (datetime(2026, 12, 1, 10, 0, 0, tzinfo=timezone.utc), "2026-12-01T10:00:00Z"),
    (datetime(2026, 12, 1, 10, 0, 0, 123456, tzinfo=timezone.utc), "2026-12-01T10:00:00.123456Z"),
    (datetime(2026, 12, 1, 15, 30, 0, tzinfo=timezone(timedelta(hours=5, minutes=30))), "2026-12-01T10:00:00Z"),
    (datetime(2026, 12, 1, 23, 30, 0, tzinfo=timezone(timedelta(hours=-5))), "2026-12-02T04:30:00Z"),
    (datetime(2026, 12, 1, 10, 0, 0), "2026-12-01T10:00:00"),
    pytest.param(datetime(2023, 1, 1, 10, 0, 0, 123456, tzinfo=_NoOffset()), "2023-01-01T10:00:00.123456",
                 id="tzinfo-without-offset-is-naive"),
    pytest.param(datetime(1, 1, 1, 0, 0, 0, tzinfo=timezone.utc), "0001-01-01T00:00:00Z",
                 id="year-1-four-digits"),
    pytest.param(datetime(999, 12, 31, 23, 59, 59, 5, tzinfo=timezone.utc), "0999-12-31T23:59:59.000005Z",
                 id="year-999-four-digits"),
    pytest.param(datetime(9999, 12, 31, 23, 59, 59, tzinfo=timezone.utc), "9999-12-31T23:59:59Z",
                 id="year-9999"),
    pytest.param(datetime(1, 1, 1, 0, 0, 0, tzinfo=timezone(timedelta(hours=5, minutes=30))),
                 "0001-01-01T00:00:00+05:30", id="range-edge-keeps-offset"),
])
def test_format_datetime(value, expected):
    assert format_datetime(value) == expected


def test_tzinfo_without_offset_is_treated_as_naive():
    value = datetime(2026, 12, 1, 10, 0, 0, tzinfo=_NoOffset())
    assert value.tzinfo is not None
    assert value.utcoffset() is None
    assert format_datetime(value) == "2026-12-01T10:00:00"


def test_format_datetime_never_writes_a_numeric_offset_for_aware_values():
    for hours in (0, 5.5, -3, 9):
        value = datetime(2026, 12, 1, 10, 0, 0, tzinfo=timezone(timedelta(hours=hours)))
        result = format_datetime(value)
        assert "+" not in result
        assert result.endswith("Z")
