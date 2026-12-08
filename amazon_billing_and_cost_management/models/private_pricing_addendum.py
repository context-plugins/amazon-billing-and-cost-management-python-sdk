from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contract_restriction import ContractRestrictionOrStr
from .interval import Interval, IntervalDict
from .legal_entity import LegalEntity, LegalEntityDict


class PrivatePricingAddendum(SdkBaseModel):
    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the private pricing addendum."""

    contract_term: Interval = Field(alias="contractTerm")
    eligible_payer_accounts: list[str] = Field(alias="eligiblePayerAccounts")
    """The payer accounts that are eligible under the private pricing addendum. The list contains at most 100 account
    IDs."""

    investment_accounts: list[str] = Field(alias="investmentAccounts")
    """The accounts that are eligible to receive investments under the private pricing addendum. An
    InvestmentDistribution must target one of these accounts. The list contains at most 100 account IDs."""

    legal_entities: list[LegalEntity] = Field(alias="legalEntities")
    """The legal entities on the private pricing addendum. The list contains at most 10 legal entities."""

    contract_restrictions: Optional[list[ContractRestrictionOrStr]] = Field(default=UNSET, alias="contractRestrictions")
    """The restrictions that limit the self-service actions you can take on the private pricing addendum. An empty or
    absent value indicates that no restrictions apply. The list contains at most 10 restrictions."""


class PrivatePricingAddendumDict(TypedDict):
    contract_arn: str
    contract_term: IntervalDict
    eligible_payer_accounts: list[str]
    investment_accounts: list[str]
    legal_entities: list[LegalEntityDict]
    contract_restrictions: NotRequired[list[ContractRestrictionOrStr]]
