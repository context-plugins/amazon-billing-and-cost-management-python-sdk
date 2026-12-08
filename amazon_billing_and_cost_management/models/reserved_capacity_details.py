from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dynamo_db_capacity_details import DynamoDbCapacityDetails, DynamoDbCapacityDetailsDict


class ReservedCapacityDetails(SdkBaseModel):
    dynamo_db_capacity_details: Optional[DynamoDbCapacityDetails] = Field(
        default=UNSET, alias="DynamoDBCapacityDetails"
    )


class ReservedCapacityDetailsDict(TypedDict):
    dynamo_db_capacity_details: NotRequired[DynamoDbCapacityDetailsDict]
