from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.anomaly_detection import AsyncAnomalyDetection
from .apis.anomaly_monitor_api import AsyncAnomalyMonitorApi
from .apis.anomaly_subscription_api import AsyncAnomalySubscriptionApi
from .apis.bill_estimate import AsyncBillEstimate
from .apis.bill_scenario import AsyncBillScenario
from .apis.bill_scenario_commitment_modification import AsyncBillScenarioCommitmentModification
from .apis.bill_scenario_usage_modification import AsyncBillScenarioUsageModification
from .apis.billing_view import AsyncBillingView
from .apis.budget_actions import AsyncBudgetActions
from .apis.budgets import AsyncBudgets
from .apis.contract import AsyncContract
from .apis.contractual_investment_attestation import AsyncContractualInvestmentAttestation
from .apis.cost_and_usage import AsyncCostAndUsage
from .apis.cost_categories import AsyncCostCategories
from .apis.cost_category_definition import AsyncCostCategoryDefinition
from .apis.dashboard import AsyncDashboard
from .apis.export_api import AsyncExportApi
from .apis.forecasting import AsyncForecasting
from .apis.invoice_unit_api import AsyncInvoiceUnitApi
from .apis.notifications import AsyncNotifications
from .apis.operations import AsyncOperations
from .apis.procurement_portal_preference_api import AsyncProcurementPortalPreferenceApi
from .apis.recommendations import AsyncRecommendations
from .apis.report_definition_api import AsyncReportDefinitionApi
from .apis.scheduled_report_api import AsyncScheduledReportApi
from .apis.source_view import AsyncSourceView
from .apis.subscriber_api import AsyncSubscriberApi
from .apis.tags import AsyncTags
from .apis.workload_estimate import AsyncWorkloadEstimate
from .apis.workload_estimate_usage import AsyncWorkloadEstimateUsage
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonBillingAndCostManagementClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonBillingAndCostManagementClient(BaseAmazonBillingAndCostManagementClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def anomaly_detection(self) -> AsyncAnomalyDetection:
        return AsyncAnomalyDetection(self._raw_client, self._server, self._auth)

    @cached_property
    def anomaly_monitor_api(self) -> AsyncAnomalyMonitorApi:
        return AsyncAnomalyMonitorApi(self._raw_client, self._server, self._auth)

    @cached_property
    def anomaly_subscription_api(self) -> AsyncAnomalySubscriptionApi:
        return AsyncAnomalySubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_estimate(self) -> AsyncBillEstimate:
        return AsyncBillEstimate(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_scenario(self) -> AsyncBillScenario:
        return AsyncBillScenario(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_scenario_commitment_modification(self) -> AsyncBillScenarioCommitmentModification:
        return AsyncBillScenarioCommitmentModification(self._raw_client, self._server, self._auth)

    @cached_property
    def bill_scenario_usage_modification(self) -> AsyncBillScenarioUsageModification:
        return AsyncBillScenarioUsageModification(self._raw_client, self._server, self._auth)

    @cached_property
    def billing_view(self) -> AsyncBillingView:
        return AsyncBillingView(self._raw_client, self._server, self._auth)

    @cached_property
    def budget_actions(self) -> AsyncBudgetActions:
        return AsyncBudgetActions(self._raw_client, self._server, self._auth)

    @cached_property
    def budgets(self) -> AsyncBudgets:
        return AsyncBudgets(self._raw_client, self._server, self._auth)

    @cached_property
    def contract(self) -> AsyncContract:
        return AsyncContract(self._raw_client, self._server, self._auth)

    @cached_property
    def contractual_investment_attestation(self) -> AsyncContractualInvestmentAttestation:
        return AsyncContractualInvestmentAttestation(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_and_usage(self) -> AsyncCostAndUsage:
        return AsyncCostAndUsage(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_categories(self) -> AsyncCostCategories:
        return AsyncCostCategories(self._raw_client, self._server, self._auth)

    @cached_property
    def cost_category_definition(self) -> AsyncCostCategoryDefinition:
        return AsyncCostCategoryDefinition(self._raw_client, self._server, self._auth)

    @cached_property
    def dashboard(self) -> AsyncDashboard:
        return AsyncDashboard(self._raw_client, self._server, self._auth)

    @cached_property
    def export_api(self) -> AsyncExportApi:
        return AsyncExportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def forecasting(self) -> AsyncForecasting:
        return AsyncForecasting(self._raw_client, self._server, self._auth)

    @cached_property
    def invoice_unit_api(self) -> AsyncInvoiceUnitApi:
        return AsyncInvoiceUnitApi(self._raw_client, self._server, self._auth)

    @cached_property
    def notifications(self) -> AsyncNotifications:
        return AsyncNotifications(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def procurement_portal_preference_api(self) -> AsyncProcurementPortalPreferenceApi:
        return AsyncProcurementPortalPreferenceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def recommendations(self) -> AsyncRecommendations:
        return AsyncRecommendations(self._raw_client, self._server, self._auth)

    @cached_property
    def report_definition_api(self) -> AsyncReportDefinitionApi:
        return AsyncReportDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def scheduled_report_api(self) -> AsyncScheduledReportApi:
        return AsyncScheduledReportApi(self._raw_client, self._server, self._auth)

    @cached_property
    def source_view(self) -> AsyncSourceView:
        return AsyncSourceView(self._raw_client, self._server, self._auth)

    @cached_property
    def subscriber_api(self) -> AsyncSubscriberApi:
        return AsyncSubscriberApi(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def workload_estimate(self) -> AsyncWorkloadEstimate:
        return AsyncWorkloadEstimate(self._raw_client, self._server, self._auth)

    @cached_property
    def workload_estimate_usage(self) -> AsyncWorkloadEstimateUsage:
        return AsyncWorkloadEstimateUsage(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonBillingAndCostManagementClient
