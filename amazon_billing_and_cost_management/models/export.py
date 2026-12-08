from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_query import DataQuery, DataQueryDict
from .destination_configurations import DestinationConfigurations, DestinationConfigurationsDict
from .refresh_cadence import RefreshCadence, RefreshCadenceDict


class Export(SdkBaseModel):
    export_arn: Optional[str] = Field(default=UNSET, alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""

    name: str = Field(alias="Name")
    """The name of this specific data export."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for this specific data export."""

    data_query: DataQuery = Field(alias="DataQuery")
    destination_configurations: DestinationConfigurations = Field(alias="DestinationConfigurations")
    refresh_cadence: RefreshCadence = Field(alias="RefreshCadence")


class ExportDict(TypedDict):
    export_arn: NotRequired[str]
    name: str
    description: NotRequired[str]
    data_query: DataQueryDict
    destination_configurations: DestinationConfigurationsDict
    refresh_cadence: RefreshCadenceDict
