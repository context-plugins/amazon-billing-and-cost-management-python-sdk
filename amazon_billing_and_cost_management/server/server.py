from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_aws_cost_explorer_service_bill_estimate_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_bill_estimate_api.resolve(path)

    def default_aws_cost_explorer_service_billing_view_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_billing_view_api.resolve(path)

    def default_aws_cost_explorer_service_budget_actions_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_budget_actions_api.resolve(path)

    def default_aws_cost_explorer_service_dashboard_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_dashboard_api.resolve(path)

    def default_aws_cost_explorer_service_export_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_export_api.resolve(path)

    def default_aws_cost_explorer_service_invoice_unit_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_invoice_unit_api.resolve(path)

    def default_aws_cost_explorer_service_operations_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_operations_api.resolve(path)

    def quaternary(self, path: str) -> UrlTemplate:
        return self.config.quaternary.resolve(path)

    def septenary(self, path: str) -> UrlTemplate:
        return self.config.septenary.resolve(path)

    def denary(self, path: str) -> UrlTemplate:
        return self.config.denary.resolve(path)

    def server_savingsplans_region_amazonaws_com(self, path: str) -> UrlTemplate:
        return self.config.server_savingsplans_region_amazonaws_com.resolve(path)

    def server_tax_region_amazonaws_com(self, path: str) -> UrlTemplate:
        return self.config.server_tax_region_amazonaws_com.resolve(path)

    def server_api_pricing_region_amazonaws_com(self, path: str) -> UrlTemplate:
        return self.config.server_api_pricing_region_amazonaws_com.resolve(path)

    def default_aws_cost_explorer_service_report_definition_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_cost_explorer_service_report_definition_api.resolve(path)
