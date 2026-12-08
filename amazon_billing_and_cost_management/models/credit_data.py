from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount import Amount, AmountDict
from .enums.application_type import ApplicationTypeOrStr
from .enums.credit_sharing_type import CreditSharingTypeOrStr
from .enums.credit_status import CreditStatusOrStr


class CreditData(SdkBaseModel):
    credit_id: str = Field(alias="creditId")
    """The unique identifier for the credit."""

    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID that owns the credit."""

    credit_type: str = Field(alias="creditType")
    """The type of credit. Examples: Promotion, Refund, TrueUp."""

    initial_amount: Amount = Field(alias="initialAmount")
    remaining_amount: Amount = Field(alias="remainingAmount")
    estimated_amount: Optional[Amount] = Field(default=UNSET, alias="estimatedAmount")
    applicable_product_names: Optional[list[str]] = Field(default=UNSET, alias="applicableProductNames")
    """The names of Amazon Web Services services this credit applies to."""

    description: str
    """A human-readable description of the credit."""

    start_date: str = Field(alias="startDate")
    """The date the credit becomes valid, as Unix epoch seconds."""

    end_date: Optional[str] = Field(default=UNSET, alias="endDate")
    """The date the credit expires, as Unix epoch seconds."""

    exhaust_date: Optional[str] = Field(default=UNSET, alias="exhaustDate")
    """The date the credit balance reached zero, as Unix epoch seconds."""

    application_type: Optional[ApplicationTypeOrStr] = Field(default=UNSET, alias="applicationType")
    """When the credit is applied during bill computation. Valid values: BEFORE_CROSS_SERVICE_DISCOUNTS,
    AFTER_DISCOUNTS."""

    shareable_accounts: Optional[list[str]] = Field(default=UNSET, alias="shareableAccounts")
    """The Amazon Web Services account IDs entitled to apply this credit."""

    account_has_credit_sharing_enabled: Optional[bool] = Field(default=UNSET, alias="accountHasCreditSharingEnabled")
    """Whether the owning account has account-level credit sharing turned on."""

    credit_console_visibility: Optional[str] = Field(default=UNSET, alias="creditConsoleVisibility")
    """The display configuration for the credit in the Amazon Web Services Billing console."""

    credit_sharing_type: Optional[CreditSharingTypeOrStr] = Field(default=UNSET, alias="creditSharingType")
    """The sharing configuration for the credit. Valid values: DEFAULT, DISABLED, CUSTOM, COST_CATEGORY_RULE."""

    cost_category_arn: Optional[str] = Field(default=UNSET, alias="costCategoryArn")
    """The Amazon Resource Name (ARN) of the Cost Category controlling the credit's sharing scope. Present only when
    creditSharingType is COST_CATEGORY_RULE."""

    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    """The rule name within the Cost Category. Present only when creditSharingType is COST_CATEGORY_RULE."""

    credit_status: Optional[CreditStatusOrStr] = Field(default=UNSET, alias="creditStatus")
    """Whether the credit participates in billing runs. Valid values: ENABLED, DISABLED."""

    purchase_type_applications: Optional[list[str]] = Field(default=UNSET, alias="purchaseTypeApplications")
    """Restricts which purchase types this credit applies to. When null or omitted, the credit applies to all purchase
    types."""


class CreditDataDict(TypedDict):
    credit_id: str
    account_id: str
    credit_type: str
    initial_amount: AmountDict
    remaining_amount: AmountDict
    estimated_amount: NotRequired[AmountDict]
    applicable_product_names: NotRequired[list[str]]
    description: str
    start_date: str
    end_date: NotRequired[str]
    exhaust_date: NotRequired[str]
    application_type: NotRequired[ApplicationTypeOrStr]
    shareable_accounts: NotRequired[list[str]]
    account_has_credit_sharing_enabled: NotRequired[bool]
    credit_console_visibility: NotRequired[str]
    credit_sharing_type: NotRequired[CreditSharingTypeOrStr]
    cost_category_arn: NotRequired[str]
    rule_name: NotRequired[str]
    credit_status: NotRequired[CreditStatusOrStr]
    purchase_type_applications: NotRequired[list[str]]
