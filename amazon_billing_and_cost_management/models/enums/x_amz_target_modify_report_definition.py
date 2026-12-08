from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyReportDefinition(str, Enum):
    AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_MODIFY_REPORT_DEFINITION = "AWSOrigamiServiceGatewayService.ModifyReportDefinition"

    __str__ = str.__str__


XAmzTargetModifyReportDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetModifyReportDefinition | str, open_enum_validator(XAmzTargetModifyReportDefinition)
]
