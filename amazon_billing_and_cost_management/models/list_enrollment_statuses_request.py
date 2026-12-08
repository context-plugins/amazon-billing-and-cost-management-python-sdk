from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEnrollmentStatusesRequest(SdkBaseModel):
    include_organization_info: Optional[str] = Field(default=UNSET, alias="includeOrganizationInfo")
    """Indicates whether to return the enrollment status for the organization."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account ID of a member account in the organization."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of objects that are returned for the request."""


class ListEnrollmentStatusesRequestDict(TypedDict):
    include_organization_info: NotRequired[str]
    account_id: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
