from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSubscribersForNotificationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSubscribersForNotificationError:
    def map(self, status_code: int, content: bytes) -> DescribeSubscribersForNotificationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_subscribers_for_notification_error_mapper: Final[
    ErrorMapper[DescribeSubscribersForNotificationErrorBody]
] = _DescribeSubscribersForNotificationError()
