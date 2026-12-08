from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .auto_transfer_billing_group_creation_preference import (
    AutoTransferBillingGroupCreationPreference,
    AutoTransferBillingGroupCreationPreferenceDict,
)


class UpdateBillingTransferPreferenceOutput(SdkBaseModel):
    responsibility_transfer_arn: str = Field(alias="ResponsibilityTransferArn")
    """The Amazon Resource Name (ARN) of the billing transfer that the preference applies to."""

    auto_billing_transfer_billing_group_creation: AutoTransferBillingGroupCreationPreference = Field(
        alias="AutoBillingTransferBillingGroupCreation"
    )
    last_modified_time: int = Field(alias="LastModifiedTime")
    """The most recent time when the preference was modified."""


class UpdateBillingTransferPreferenceOutputDict(TypedDict):
    responsibility_transfer_arn: str
    auto_billing_transfer_billing_group_creation: AutoTransferBillingGroupCreationPreferenceDict
    last_modified_time: int
