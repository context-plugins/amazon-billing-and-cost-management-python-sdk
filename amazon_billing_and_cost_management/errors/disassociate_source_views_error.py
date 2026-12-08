from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateSourceViewsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateSourceViewsError:
    def map(self, status_code: int, content: bytes) -> DisassociateSourceViewsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_source_views_error_mapper: Final[
    ErrorMapper[DisassociateSourceViewsErrorBody]
] = _DisassociateSourceViewsError()
