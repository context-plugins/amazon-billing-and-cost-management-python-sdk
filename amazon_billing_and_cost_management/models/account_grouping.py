from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountGrouping(SdkBaseModel):
    linked_account_ids: Optional[list[str]] = Field(default=UNSET, alias="LinkedAccountIds")
    """The account IDs that make up the billing group. Account IDs must be a part of the consolidated billing family,
    and not associated with another billing group."""

    auto_associate: Optional[bool] = Field(default=UNSET, alias="AutoAssociate")
    """Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join
    your consolidated billing family."""

    responsibility_transfer_arn: Optional[str] = Field(default=UNSET, alias="ResponsibilityTransferArn")
    """The Amazon Resource Name (ARN) that identifies the transfer relationship owned by the Bill Transfer account
    (caller account). When specified, the PrimaryAccountId is no longer required."""


class AccountGroupingDict(TypedDict):
    linked_account_ids: NotRequired[list[str]]
    auto_associate: NotRequired[bool]
    responsibility_transfer_arn: NotRequired[str]
