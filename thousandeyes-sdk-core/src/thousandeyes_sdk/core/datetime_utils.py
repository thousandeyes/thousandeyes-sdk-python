# Copyright 2024 Cisco Systems, Inc. and its affiliates
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#

from datetime import datetime, timezone


def format_datetime(value: datetime) -> str:
    """Formats a datetime the way the ThousandEyes API expects it.

    Aware values are converted to UTC and written as ``YYYY-MM-DDTHH:MM:SS[.ffffff]Z``.
    The API rejects offsets written without a colon (``+0000``), which is what ``strftime("%z")`` produces.
    Naive values carry no zone, so they are written as they are instead of guessing one. A datetime is naive when
    ``utcoffset()`` is ``None``, which also covers a ``tzinfo`` that cannot provide an offset; checking only
    ``tzinfo is None`` would let ``astimezone()`` guess the machine's local zone and shift the time.
    """
    if value.utcoffset() is None:
        return value.isoformat()
    try:
        utc = value.astimezone(timezone.utc)
    except OverflowError:
        # at the edge of the supported range (e.g. year 1 with a positive offset) UTC is not representable
        return value.isoformat()
    # isoformat() always writes a four-digit year, unlike strftime("%Y") on some platforms (e.g. glibc)
    return utc.replace(tzinfo=None).isoformat() + "Z"
