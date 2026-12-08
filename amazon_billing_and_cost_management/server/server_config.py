from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://ce.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceBillEstimateApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bcm-pricing-calculator.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceBillEstimateApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceBillingViewApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://billing.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceBillingViewApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceBudgetActionsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://budgets.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceBudgetActionsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceDashboardApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bcm-dashboards.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceDashboardApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceExportApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bcm-data-exports.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceExportApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceInvoiceUnitApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://invoicing.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceInvoiceUnitApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceOperationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://billingconductor.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceOperationsApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class QuaternaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://freetier.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class QuaternaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class SeptenaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://cost-optimization-hub.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class SeptenaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DenaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://bcm-recommended-actions.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DenaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerSavingsplansRegionAmazonawsComConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://savingsplans.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class ServerSavingsplansRegionAmazonawsComConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerTaxRegionAmazonawsComConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://tax.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class ServerTaxRegionAmazonawsComConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerApiPricingRegionAmazonawsComConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://api.pricing.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class ServerApiPricingRegionAmazonawsComConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsCostExplorerServiceReportDefinitionApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://cur.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsCostExplorerServiceReportDefinitionApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_aws_cost_explorer_service_bill_estimate_api: DefaultAwsCostExplorerServiceBillEstimateApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceBillEstimateApiConfig
    )
    default_aws_cost_explorer_service_billing_view_api: DefaultAwsCostExplorerServiceBillingViewApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceBillingViewApiConfig
    )
    default_aws_cost_explorer_service_budget_actions_api: DefaultAwsCostExplorerServiceBudgetActionsApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceBudgetActionsApiConfig
    )
    default_aws_cost_explorer_service_dashboard_api: DefaultAwsCostExplorerServiceDashboardApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceDashboardApiConfig
    )
    default_aws_cost_explorer_service_export_api: DefaultAwsCostExplorerServiceExportApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceExportApiConfig
    )
    default_aws_cost_explorer_service_invoice_unit_api: DefaultAwsCostExplorerServiceInvoiceUnitApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceInvoiceUnitApiConfig
    )
    default_aws_cost_explorer_service_operations_api: DefaultAwsCostExplorerServiceOperationsApiConfig = Field(
        default_factory=DefaultAwsCostExplorerServiceOperationsApiConfig
    )
    quaternary: QuaternaryConfig = Field(default_factory=QuaternaryConfig)
    septenary: SeptenaryConfig = Field(default_factory=SeptenaryConfig)
    denary: DenaryConfig = Field(default_factory=DenaryConfig)
    server_savingsplans_region_amazonaws_com: ServerSavingsplansRegionAmazonawsComConfig = Field(
        default_factory=ServerSavingsplansRegionAmazonawsComConfig
    )
    server_tax_region_amazonaws_com: ServerTaxRegionAmazonawsComConfig = Field(
        default_factory=ServerTaxRegionAmazonawsComConfig
    )
    server_api_pricing_region_amazonaws_com: ServerApiPricingRegionAmazonawsComConfig = Field(
        default_factory=ServerApiPricingRegionAmazonawsComConfig
    )
    default_aws_cost_explorer_service_report_definition_api: (
        DefaultAwsCostExplorerServiceReportDefinitionApiConfig
    ) = Field(default_factory=DefaultAwsCostExplorerServiceReportDefinitionApiConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_aws_cost_explorer_service_bill_estimate_api: NotRequired[
        DefaultAwsCostExplorerServiceBillEstimateApiConfigDict
    ]
    default_aws_cost_explorer_service_billing_view_api: NotRequired[
        DefaultAwsCostExplorerServiceBillingViewApiConfigDict
    ]
    default_aws_cost_explorer_service_budget_actions_api: NotRequired[
        DefaultAwsCostExplorerServiceBudgetActionsApiConfigDict
    ]
    default_aws_cost_explorer_service_dashboard_api: NotRequired[DefaultAwsCostExplorerServiceDashboardApiConfigDict]
    default_aws_cost_explorer_service_export_api: NotRequired[DefaultAwsCostExplorerServiceExportApiConfigDict]
    default_aws_cost_explorer_service_invoice_unit_api: NotRequired[
        DefaultAwsCostExplorerServiceInvoiceUnitApiConfigDict
    ]
    default_aws_cost_explorer_service_operations_api: NotRequired[DefaultAwsCostExplorerServiceOperationsApiConfigDict]
    quaternary: NotRequired[QuaternaryConfigDict]
    septenary: NotRequired[SeptenaryConfigDict]
    denary: NotRequired[DenaryConfigDict]
    server_savingsplans_region_amazonaws_com: NotRequired[ServerSavingsplansRegionAmazonawsComConfigDict]
    server_tax_region_amazonaws_com: NotRequired[ServerTaxRegionAmazonawsComConfigDict]
    server_api_pricing_region_amazonaws_com: NotRequired[ServerApiPricingRegionAmazonawsComConfigDict]
    default_aws_cost_explorer_service_report_definition_api: NotRequired[
        DefaultAwsCostExplorerServiceReportDefinitionApiConfigDict
    ]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
