from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateContractRequest(SdkBaseModel):
    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the contract to associate with your account."""

    contract_document_id: str = Field(alias="contractDocumentId")
    """The contract ID from the contract document. It can be found in the top right corner of your contract's pages.
    This value confirms that you have access to the contract you are associating."""


class AssociateContractRequestDict(TypedDict):
    contract_arn: str
    contract_document_id: str
