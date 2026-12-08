from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contract_details import ContractDetails, ContractDetailsDict


class GetContractInformationResponse(SdkBaseModel):
    contract: ContractDetails
    """Exactly one member is set."""


class GetContractInformationResponseDict(TypedDict):
    contract: ContractDetailsDict
