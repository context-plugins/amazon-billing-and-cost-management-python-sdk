from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutReportDefinition(str, Enum):
    AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_PUT_REPORT_DEFINITION = "AWSOrigamiServiceGatewayService.PutReportDefinition"

    __str__ = str.__str__


XAmzTargetPutReportDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetPutReportDefinition | str, open_enum_validator(XAmzTargetPutReportDefinition)
]
