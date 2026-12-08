from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceReportDefinitionApi(str, Enum):
    AWS_ORIGAMI_SERVICE_GATEWAY_SERVICE_DELETE_REPORT_DEFINITION = "AWSOrigamiServiceGatewayService.DeleteReportDefinition"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceReportDefinitionApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceReportDefinitionApi),
]
