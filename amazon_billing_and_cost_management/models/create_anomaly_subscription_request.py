from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_subscription import AnomalySubscription, AnomalySubscriptionDict
from .resource_tag import ResourceTag, ResourceTagDict


class CreateAnomalySubscriptionRequest(SdkBaseModel):
    anomaly_subscription: AnomalySubscription = Field(alias="AnomalySubscription")
    resource_tags: Optional[list[ResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """An optional list of tags to associate with the specified AnomalySubscription . You can use resource tags to
    control access to your subscription using IAM policies. Each tag consists of a key and a value, and each key must be
    unique for the resource. The following restrictions apply to resource tags: Although the maximum number of array
    members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web
    Services use The maximum length of a key is 128 characters The maximum length of a value is 256 characters Keys and
    values can only contain alphan"""


class CreateAnomalySubscriptionRequestDict(TypedDict):
    anomaly_subscription: AnomalySubscriptionDict
    resource_tags: NotRequired[list[ResourceTagDict]]
