from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.get_cost_and_usage_error import GetCostAndUsageErrorBody, get_cost_and_usage_error_mapper
from ..errors.get_cost_and_usage_with_resources_error import (
    GetCostAndUsageWithResourcesErrorBody,
    get_cost_and_usage_with_resources_error_mapper,
)
from ..errors.get_dimension_values_error import GetDimensionValuesErrorBody, get_dimension_values_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_cost_and_usage_api import (
    XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr,
)
from ..models.enums.x_amz_target_get_cost_and_usage_with_resources import XAmzTargetGetCostAndUsageWithResourcesOrStr
from ..models.enums.x_amz_target_get_dimension_values import XAmzTargetGetDimensionValuesOrStr
from ..server.server import Server


class CostAndUsage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CostAndUsageWithRawResponse(client, server, auth)

    def get_cost_and_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that
        you want the request to return. For example, you can specify BlendedCosts or UsageQuantity. You can also filter
        and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a complete list
        of valid dimensions, see the GetDimensionValues operation. Management account in an organization in
        Organizations have access to all member accounts. For information about filter limitations, see Quotas and
        restrictions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_cost_and_usage(x_amz_target, request_options=request_options))

    def get_cost_and_usage_with_resources(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageWithResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves cost and usage metrics with resources for your account. You can specify which cost and
        usage-related metric, such as BlendedCosts or UsageQuantity, that you want the request to return. You can also
        filter and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a
        complete list of valid dimensions, see the GetDimensionValues operation. Management account in an organization
        in Organizations have access to all member accounts. Hourly granularity is only available for EC2-Instances
        (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity.
        This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For
        information about how to access the Settings page, see Controlling Access for Cost Explorer in the Billing and
        Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_cost_and_usage_with_resources(x_amz_target, request_options=request_options)
        )

    def get_dimension_values(
        self, x_amz_target: XAmzTargetGetDimensionValuesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves all available filter values for a specified filter over a period of time. You can search the
        dimension values for an arbitrary string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_dimension_values(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CostAndUsageWithRawResponse:
        return self._with_raw_response


class AsyncCostAndUsage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCostAndUsageWithRawResponse(client, server, auth)

    async def get_cost_and_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that
        you want the request to return. For example, you can specify BlendedCosts or UsageQuantity. You can also filter
        and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a complete list
        of valid dimensions, see the GetDimensionValues operation. Management account in an organization in
        Organizations have access to all member accounts. For information about filter limitations, see Quotas and
        restrictions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_cost_and_usage(x_amz_target, request_options=request_options))

    async def get_cost_and_usage_with_resources(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageWithResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves cost and usage metrics with resources for your account. You can specify which cost and
        usage-related metric, such as BlendedCosts or UsageQuantity, that you want the request to return. You can also
        filter and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a
        complete list of valid dimensions, see the GetDimensionValues operation. Management account in an organization
        in Organizations have access to all member accounts. Hourly granularity is only available for EC2-Instances
        (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity.
        This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For
        information about how to access the Settings page, see Controlling Access for Cost Explorer in the Billing and
        Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_cost_and_usage_with_resources(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_dimension_values(
        self,
        x_amz_target: XAmzTargetGetDimensionValuesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves all available filter values for a specified filter over a period of time. You can search the
        dimension values for an arbitrary string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_dimension_values(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCostAndUsageWithRawResponse:
        return self._with_raw_response


class CostAndUsageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_cost_and_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostAndUsageErrorBody]:
        """Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that
        you want the request to return. For example, you can specify BlendedCosts or UsageQuantity. You can also filter
        and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a complete list
        of valid dimensions, see the GetDimensionValues operation. Management account in an organization in
        Organizations have access to all member accounts. For information about filter limitations, see Quotas and
        restrictions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostAndUsage"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_and_usage_error_mapper,
            request_options=request_options,
        )

    def get_cost_and_usage_with_resources(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageWithResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostAndUsageWithResourcesErrorBody]:
        """Retrieves cost and usage metrics with resources for your account. You can specify which cost and
        usage-related metric, such as BlendedCosts or UsageQuantity, that you want the request to return. You can also
        filter and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a
        complete list of valid dimensions, see the GetDimensionValues operation. Management account in an organization
        in Organizations have access to all member accounts. Hourly granularity is only available for EC2-Instances
        (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity.
        This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For
        information about how to access the Settings page, see Controlling Access for Cost Explorer in the Billing and
        Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostAndUsageWithResources"),
            headers=[
                param[XAmzTargetGetCostAndUsageWithResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_and_usage_with_resources_error_mapper,
            request_options=request_options,
        )

    def get_dimension_values(
        self, x_amz_target: XAmzTargetGetDimensionValuesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDimensionValuesErrorBody]:
        """Retrieves all available filter values for a specified filter over a period of time. You can search the
        dimension values for an arbitrary string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDimensionValues"),
            headers=[
                param[XAmzTargetGetDimensionValuesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_dimension_values_error_mapper,
            request_options=request_options,
        )


class AsyncCostAndUsageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_cost_and_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostAndUsageErrorBody]:
        """Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that
        you want the request to return. For example, you can specify BlendedCosts or UsageQuantity. You can also filter
        and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a complete list
        of valid dimensions, see the GetDimensionValues operation. Management account in an organization in
        Organizations have access to all member accounts. For information about filter limitations, see Quotas and
        restrictions in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostAndUsage"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceCostAndUsageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_and_usage_error_mapper,
            request_options=request_options,
        )

    async def get_cost_and_usage_with_resources(
        self,
        x_amz_target: XAmzTargetGetCostAndUsageWithResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostAndUsageWithResourcesErrorBody]:
        """Retrieves cost and usage metrics with resources for your account. You can specify which cost and
        usage-related metric, such as BlendedCosts or UsageQuantity, that you want the request to return. You can also
        filter and group your data by various dimensions, such as SERVICE or AZ, in a specific time range. For a
        complete list of valid dimensions, see the GetDimensionValues operation. Management account in an organization
        in Organizations have access to all member accounts. Hourly granularity is only available for EC2-Instances
        (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity.
        This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For
        information about how to access the Settings page, see Controlling Access for Cost Explorer in the Billing and
        Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostAndUsageWithResources"),
            headers=[
                param[XAmzTargetGetCostAndUsageWithResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_and_usage_with_resources_error_mapper,
            request_options=request_options,
        )

    async def get_dimension_values(
        self,
        x_amz_target: XAmzTargetGetDimensionValuesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDimensionValuesErrorBody]:
        """Retrieves all available filter values for a specified filter over a period of time. You can search the
        dimension values for an arbitrary string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDimensionValues"),
            headers=[
                param[XAmzTargetGetDimensionValuesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_dimension_values_error_mapper,
            request_options=request_options,
        )
