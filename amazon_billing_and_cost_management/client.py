from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.anomaly_detection import AnomalyDetection
from .apis.anomaly_monitor_api import AnomalyMonitorApi
from .apis.anomaly_subscription_api import AnomalySubscriptionApi
from .apis.bill_estimate import BillEstimate
from .apis.bill_scenario import BillScenario
from .apis.bill_scenario_commitment_modification import BillScenarioCommitmentModification
from .apis.bill_scenario_usage_modification import BillScenarioUsageModification
from .apis.billing_view import BillingView
from .apis.budget_actions import BudgetActions
from .apis.budgets import Budgets
from .apis.contract import Contract
from .apis.contractual_investment_attestation import ContractualInvestmentAttestation
from .apis.cost_and_usage import CostAndUsage
from .apis.cost_categories import CostCategories
from .apis.cost_category_definition import CostCategoryDefinition
from .apis.dashboard import Dashboard
from .apis.export_api import ExportApi
from .apis.forecasting import Forecasting
from .apis.invoice_unit_api import InvoiceUnitApi
from .apis.notifications import Notifications
from .apis.operations import Operations
from .apis.procurement_portal_preference_api import ProcurementPortalPreferenceApi
from .apis.recommendations import Recommendations
from .apis.report_definition_api import ReportDefinitionApi
from .apis.scheduled_report_api import ScheduledReportApi
from .apis.source_view import SourceView
from .apis.subscriber_api import SubscriberApi
from .apis.tags import Tags
from .apis.workload_estimate import WorkloadEstimate
from .apis.workload_estimate_usage import WorkloadEstimateUsage
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonBillingAndCostManagementClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonBillingAndCostManagementClient(BaseAmazonBillingAndCostManagementClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonBillingAndCostManagementClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_BILLING_AND_COST_MANAGEMENT_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def anomaly_detection(self) -> AnomalyDetection:
        return AnomalyDetection(self._raw_client, self._server, self._auth)

    @cached_property
    def anomaly_monitor_api(self) -> AnomalyMonitorApi:
        return AnomalyMonitorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def anomaly_subscription_api(self) -> AnomalySubscriptionApi:
        return AnomalySubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_estimate(self) -> BillEstimate:
        return BillEstimate(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_scenario(self) -> BillScenario:
        return BillScenario(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_scenario_commitment_modification(self) -> BillScenarioCommitmentModification:
        return BillScenarioCommitmentModification(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_scenario_usage_modification(self) -> BillScenarioUsageModification:
        return BillScenarioUsageModification(self._raw_client, self._server, self._auth)

    @cached_property
    def billing_view(self) -> BillingView:
        return BillingView(self._raw_client, self._server, self._auth)

    @cached_property
    def budget_actions(self) -> BudgetActions:
        return BudgetActions(self._raw_client, self._server, self._auth)

    @cached_property
    def budgets(self) -> Budgets:
        return Budgets(self._raw_client, self._server, self._auth)

    @cached_property
    def contract(self) -> Contract:
        return Contract(self._raw_client, self._server, self._auth)

    @cached_property
    def contractual_investment_attestation(self) -> ContractualInvestmentAttestation:
        return ContractualInvestmentAttestation(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_and_usage(self) -> CostAndUsage:
        return CostAndUsage(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_categories(self) -> CostCategories:
        return CostCategories(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_category_definition(self) -> CostCategoryDefinition:
        return CostCategoryDefinition(self._raw_client, self._server, self._auth)

    @cached_property
    def dashboard(self) -> Dashboard:
        return Dashboard(self._raw_client, self._server, self._auth)

    @cached_property
    def export_api(self) -> ExportApi:
        return ExportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def forecasting(self) -> Forecasting:
        return Forecasting(self._raw_client, self._server, self._auth)

    @cached_property
    def invoice_unit_api(self) -> InvoiceUnitApi:
        return InvoiceUnitApi(self._raw_client, self._server, self._auth)

    @cached_property
    def notifications(self) -> Notifications:
        return Notifications(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def procurement_portal_preference_api(self) -> ProcurementPortalPreferenceApi:
        return ProcurementPortalPreferenceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def recommendations(self) -> Recommendations:
        return Recommendations(self._raw_client, self._server, self._auth)

    @cached_property
    def report_definition_api(self) -> ReportDefinitionApi:
        return ReportDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_report_api(self) -> ScheduledReportApi:
        return ScheduledReportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def source_view(self) -> SourceView:
        return SourceView(self._raw_client, self._server, self._auth)

    @cached_property
    def subscriber_api(self) -> SubscriberApi:
        return SubscriberApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def workload_estimate(self) -> WorkloadEstimate:
        return WorkloadEstimate(self._raw_client, self._server, self._auth)

    @cached_property
    def workload_estimate_usage(self) -> WorkloadEstimateUsage:
        return WorkloadEstimateUsage(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonBillingAndCostManagementClient
