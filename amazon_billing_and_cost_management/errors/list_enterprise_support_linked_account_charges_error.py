from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEnterpriseSupportLinkedAccountChargesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEnterpriseSupportLinkedAccountChargesError:
    def map(self, status_code: int, content: bytes) -> ListEnterpriseSupportLinkedAccountChargesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_enterprise_support_linked_account_charges_error_mapper: Final[
    ErrorMapper[ListEnterpriseSupportLinkedAccountChargesErrorBody]
] = _ListEnterpriseSupportLinkedAccountChargesError()
