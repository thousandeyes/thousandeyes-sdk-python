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
])
def test_format_datetime(value, expected):
    assert format_datetime(value) == expected
