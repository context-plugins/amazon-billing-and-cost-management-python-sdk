from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReportDefinitions(str, Enum):
    AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_DESCRIBE_REPORT_DEFINITIONS = "AWSOrigamiServiceGatewayService.DescribeReportDefinitions"

    __str__ = str.__str__


XAmzTargetDescribeReportDefinitionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReportDefinitions | str, open_enum_validator(XAmzTargetDescribeReportDefinitions)
]
