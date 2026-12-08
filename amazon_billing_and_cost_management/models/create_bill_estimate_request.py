from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateBillEstimateRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to create a Bill estimate."""

    name: str
    """The name of the Bill estimate that will be created. Names must be unique for an account."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional list of tags to associate with the specified BillEstimate. You can use resource tags to control
    access to your BillEstimate using IAM policies. Each tag consists of a key and a value, and each key must be unique
    for the resource. The following restrictions apply to resource tags: Although the maximum number of array members is
    200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services.
    The maximum length of a key is 128 characters. The maximum length of a value is 256 characters. Keys and values can
    only contain alphanumeric ch"""


class CreateBillEstimateRequestDict(TypedDict):
    bill_scenario_id: str
    name: str
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
