from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateSubscriberErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateSubscriberError:
    def map(self, status_code: int, content: bytes) -> CreateSubscriberErrorBody:
        match status_code:
            case 400 | 403 | 404 | 405 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_subscriber_error_mapper: Final[ErrorMapper[CreateSubscriberErrorBody]] = _CreateSubscriberError()
