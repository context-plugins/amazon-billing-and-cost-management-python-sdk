from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteBillingViewRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    force: Optional[bool] = UNSET
    """If set to true, forces deletion of the billing view even if it has derived resources (e.g. other billing views or
    budgets). Use with caution as this may break dependent resources."""


class DeleteBillingViewRequestDict(TypedDict):
    arn: str
    force: NotRequired[bool]
