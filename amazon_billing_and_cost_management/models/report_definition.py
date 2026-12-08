from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.additional_artifact import AdditionalArtifactOrStr
from .enums.additional_schema_element import AdditionalSchemaElementOrStr
from .enums.compression_aws_cost_explorer_service_report_definition_api import (
    CompressionAwsCostExplorerServiceReportDefinitionApiOrStr,
)
from .enums.format_aws_cost_explorer_service_report_definition_api import (
    FormatAwsCostExplorerServiceReportDefinitionApiOrStr,
)
from .enums.report_versioning import ReportVersioningOrStr
from .enums.s3_region import S3RegionOrStr
from .enums.time_unit_aws_cost_explorer_service_report_definition_api import (
    TimeUnitAwsCostExplorerServiceReportDefinitionApiOrStr,
)
from .report_status import ReportStatus, ReportStatusDict


class ReportDefinition(SdkBaseModel):
    report_name: str = Field(alias="ReportName")
    time_unit: TimeUnitAwsCostExplorerServiceReportDefinitionApiOrStr = Field(alias="TimeUnit")
    format: FormatAwsCostExplorerServiceReportDefinitionApiOrStr = Field(alias="Format")
    compression: CompressionAwsCostExplorerServiceReportDefinitionApiOrStr = Field(alias="Compression")
    additional_schema_elements: list[AdditionalSchemaElementOrStr] = Field(alias="AdditionalSchemaElements")
    """A list of strings that indicate additional content that Amazon Web Services includes in the report, such as
    individual resource IDs."""

    s3_bucket: str = Field(alias="S3Bucket")
    s3_prefix: str = Field(alias="S3Prefix")
    s3_region: S3RegionOrStr = Field(alias="S3Region")
    additional_artifacts: Optional[list[AdditionalArtifactOrStr]] = Field(default=UNSET, alias="AdditionalArtifacts")
    """A list of manifests that you want Amazon Web Services to create for this report."""

    refresh_closed_reports: Optional[bool] = Field(default=UNSET, alias="RefreshClosedReports")
    """Whether you want Amazon Web Services to update your reports after they have been finalized if Amazon Web Services
    detects charges related to previous months. These charges can include refunds, credits, or support fees."""

    report_versioning: Optional[ReportVersioningOrStr] = Field(default=UNSET, alias="ReportVersioning")
    """Whether you want Amazon Web Services to overwrite the previous version of each report or to deliver the report in
    addition to the previous versions."""

    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon resource name of the billing view. The BillingViewArn is needed to create Amazon Web Services Cost and
    Usage Report for each billing group maintained in the Amazon Web Services Billing Conductor service. The
    BillingViewArn for a billing group can be constructed as:
    arn:aws:billing::payer-account-id:billingview/billing-group-primary-account-id"""

    report_status: Optional[ReportStatus] = Field(default=UNSET, alias="ReportStatus")


class ReportDefinitionDict(TypedDict):
    report_name: str
    time_unit: TimeUnitAwsCostExplorerServiceReportDefinitionApiOrStr
    format: FormatAwsCostExplorerServiceReportDefinitionApiOrStr
    compression: CompressionAwsCostExplorerServiceReportDefinitionApiOrStr
    additional_schema_elements: list[AdditionalSchemaElementOrStr]
    s3_bucket: str
    s3_prefix: str
    s3_region: S3RegionOrStr
    additional_artifacts: NotRequired[list[AdditionalArtifactOrStr]]
    refresh_closed_reports: NotRequired[bool]
    report_versioning: NotRequired[ReportVersioningOrStr]
    billing_view_arn: NotRequired[str]
    report_status: NotRequired[ReportStatusDict]
