from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.association_status import AssociationStatusOrStr
from .enums.contract_type import ContractTypeOrStr
from .interval import Interval, IntervalDict


class ContractSummary(SdkBaseModel):
    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the contract. Pass this value to operations such as GetContractInformation,
    ListContractualInvestmentSummaries, and AssociateContract."""

    contract_term: Interval = Field(alias="contractTerm")
    contract_type: Optional[ContractTypeOrStr] = Field(default=UNSET, alias="contractType")
    """The classification of the contract. Valid values are Cross-Service, Service-Specific, and Other. Cross-Service
    applies across multiple Amazon Web Services services. Service-Specific applies to a specific Amazon Web Services
    service. Other applies to other arrangements."""

    association_status: AssociationStatusOrStr = Field(alias="associationStatus")
    """Indicates whether the contract is currently associated with your account. Valid values are ASSOCIATED and
    NOT_ASSOCIATED. ASSOCIATED means the contract is associated with your account. NOT_ASSOCIATED means the contract is
    not associated with your account."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time when the contract was last associated with your account."""


class ContractSummaryDict(TypedDict):
    contract_arn: str
    contract_term: IntervalDict
    contract_type: NotRequired[ContractTypeOrStr]
    association_status: AssociationStatusOrStr
    last_updated_at: NotRequired[str]
