from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSubscriberErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSubscriberError:
    def map(self, status_code: int, content: bytes) -> DeleteSubscriberErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_subscriber_error_mapper: Final[ErrorMapper[DeleteSubscriberErrorBody]] = _DeleteSubscriberError()
