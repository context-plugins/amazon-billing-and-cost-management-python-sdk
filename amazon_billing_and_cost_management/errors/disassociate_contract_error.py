from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateContractErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateContractError:
    def map(self, status_code: int, content: bytes) -> DisassociateContractErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_contract_error_mapper: Final[ErrorMapper[DisassociateContractErrorBody]] = _DisassociateContractError()
