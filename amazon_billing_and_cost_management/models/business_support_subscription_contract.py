from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BusinessSupportSubscriptionContract(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The account ID associated with this subscription contract."""

    plan_name: str = Field(alias="planName")
    """The name of the Support plan for this subscription contract. Valid values: AWSSupportBusiness (Business Support
    plan), AWSSupportDeveloper (Developer Support plan), AWSSupportEssential (Basic Support plan)."""

    contract_start_date: str = Field(alias="contractStartDate")
    """The start date of the subscription contract."""

    contract_end_date: str = Field(alias="contractEndDate")
    """The end date of the subscription contract."""


class BusinessSupportSubscriptionContractDict(TypedDict):
    account_id: str
    plan_name: str
    contract_start_date: str
    contract_end_date: str
