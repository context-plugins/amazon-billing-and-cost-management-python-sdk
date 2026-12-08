from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.monitor_dimension import MonitorDimensionOrStr
from .enums.monitor_type import MonitorTypeOrStr
from .expression import Expression, ExpressionDict


class AnomalyMonitor(SdkBaseModel):
    monitor_arn: Optional[str] = Field(default=UNSET, alias="MonitorArn")
    """The Amazon Resource Name (ARN) value."""

    monitor_name: str = Field(alias="MonitorName")
    """The name of the monitor."""

    creation_date: Optional[str] = Field(default=UNSET, alias="CreationDate")
    """The date when the monitor was created."""

    last_updated_date: Optional[str] = Field(default=UNSET, alias="LastUpdatedDate")
    """The date when the monitor was last updated."""

    last_evaluated_date: Optional[str] = Field(default=UNSET, alias="LastEvaluatedDate")
    """The date when the monitor last evaluated for anomalies."""

    monitor_type: MonitorTypeOrStr = Field(alias="MonitorType")
    """The type of the monitor. Set this to DIMENSIONAL for an Amazon Web Services managed monitor. Amazon Web Services
    managed monitors automatically track up to the top 5,000 values by cost within a dimension of your choosing. Each
    dimension value is evaluated independently. If you start incurring cost in a new value of your chosen dimension, it
    will automatically be analyzed by an Amazon Web Services managed monitor. Set this to CUSTOM for a customer managed
    monitor. Customer managed monitors let you select specific dimension values that get monitored in aggregate. For
    more information about monit"""

    monitor_dimension: Optional[MonitorDimensionOrStr] = Field(default=UNSET, alias="MonitorDimension")
    """For customer managed monitors, do not specify this field. For Amazon Web Services managed monitors, this field
    controls which cost dimension is automatically analyzed by the monitor. For TAG and COST_CATEGORY dimensions, you
    must also specify MonitorSpecification to configure the specific tag or cost category key to analyze."""

    monitor_specification: Optional[Expression] = Field(default=UNSET, alias="MonitorSpecification")
    dimensional_value_count: Optional[int] = Field(default=UNSET, alias="DimensionalValueCount")
    """The value for evaluated dimensions."""


class AnomalyMonitorDict(TypedDict):
    monitor_arn: NotRequired[str]
    monitor_name: str
    creation_date: NotRequired[str]
    last_updated_date: NotRequired[str]
    last_evaluated_date: NotRequired[str]
    monitor_type: MonitorTypeOrStr
    monitor_dimension: NotRequired[MonitorDimensionOrStr]
    monitor_specification: NotRequired[ExpressionDict]
    dimensional_value_count: NotRequired[int]
