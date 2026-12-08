from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly import Anomaly, AnomalyDict


class GetAnomaliesResponse(SdkBaseModel):
    anomalies: list[Anomaly] = Field(alias="Anomalies")
    """A list of cost anomalies."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetAnomaliesResponseDict(TypedDict):
    anomalies: list[AnomalyDict]
    next_page_token: NotRequired[str]
