from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateContractRequest(SdkBaseModel):
    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the contract to disassociate from your account."""


class DisassociateContractRequestDict(TypedDict):
    contract_arn: str
