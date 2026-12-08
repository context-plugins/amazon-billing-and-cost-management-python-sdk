from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateBillingGroupAccountGrouping(SdkBaseModel):
    auto_associate: Optional[bool] = Field(default=UNSET, alias="AutoAssociate")
    """Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join
    your consolidated billing family."""

    responsibility_transfer_arn: Optional[str] = Field(default=UNSET, alias="ResponsibilityTransferArn")
    """The Amazon Resource Name (ARN) that identifies the transfer relationship. Note: Modifications to the
    ResponsibilityTransferArn are not permitted for existing billing groups."""


class UpdateBillingGroupAccountGroupingDict(TypedDict):
    auto_associate: NotRequired[bool]
    responsibility_transfer_arn: NotRequired[str]
