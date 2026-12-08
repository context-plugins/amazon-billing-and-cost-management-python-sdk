from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter_activity_status import FilterActivityStatusOrStr
from .enums.language_code_list_account_activities_request import LanguageCodeListAccountActivitiesRequestOrStr


class ListAccountActivitiesRequest(SdkBaseModel):
    filter_activity_statuses: Optional[list[FilterActivityStatusOrStr]] = Field(
        default=UNSET, alias="filterActivityStatuses"
    )
    """The activity status filter. This field can be used to filter the response by activities status."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token from a previous paginated response. If this is specified, the response includes records beginning from
    this token (inclusive), up to the number specified by maxResults."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output."""

    language_code: Optional[LanguageCodeListAccountActivitiesRequestOrStr] = Field(default=UNSET, alias="languageCode")
    """The language code used to return translated titles."""


class ListAccountActivitiesRequestDict(TypedDict):
    filter_activity_statuses: NotRequired[list[FilterActivityStatusOrStr]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    language_code: NotRequired[LanguageCodeListAccountActivitiesRequestOrStr]
