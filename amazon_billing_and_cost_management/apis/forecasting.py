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
from ..errors.get_cost_forecast_error import GetCostForecastErrorBody, get_cost_forecast_error_mapper
from ..errors.get_usage_forecast_error import GetUsageForecastErrorBody, get_usage_forecast_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_forecasting_api import (
    XAmzTargetAwsCostExplorerServiceForecastingApiOrStr,
)
from ..models.enums.x_amz_target_get_usage_forecast import XAmzTargetGetUsageForecastOrStr
from ..server.server import Server


class Forecasting:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ForecastingWithRawResponse(client, server, auth)

    def get_cost_forecast(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceForecastingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time
        period that you select, based on your past costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; LimitExceededException
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_cost_forecast(x_amz_target, request_options=request_options))

    def get_usage_forecast(
        self, x_amz_target: XAmzTargetGetUsageForecastOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time
        period that you select, based on your past usage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; LimitExceededException;
                UnresolvableUsageUnitException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_usage_forecast(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ForecastingWithRawResponse:
        return self._with_raw_response


class AsyncForecasting:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncForecastingWithRawResponse(client, server, auth)

    async def get_cost_forecast(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceForecastingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time
        period that you select, based on your past costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; LimitExceededException
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_cost_forecast(x_amz_target, request_options=request_options))

    async def get_usage_forecast(
        self, x_amz_target: XAmzTargetGetUsageForecastOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time
        period that you select, based on your past usage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillingViewHealthStatusException; DataUnavailableException; LimitExceededException;
                UnresolvableUsageUnitException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_usage_forecast(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncForecastingWithRawResponse:
        return self._with_raw_response


class ForecastingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_cost_forecast(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceForecastingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostForecastErrorBody]:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time
        period that you select, based on your past costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostForecast"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceForecastingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_forecast_error_mapper,
            request_options=request_options,
        )

    def get_usage_forecast(
        self, x_amz_target: XAmzTargetGetUsageForecastOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUsageForecastErrorBody]:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time
        period that you select, based on your past usage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetUsageForecast"),
            headers=[
                param[XAmzTargetGetUsageForecastOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_usage_forecast_error_mapper,
            request_options=request_options,
        )


class AsyncForecastingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_cost_forecast(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceForecastingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostForecastErrorBody]:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time
        period that you select, based on your past costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostForecast"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceForecastingApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_forecast_error_mapper,
            request_options=request_options,
        )

    async def get_usage_forecast(
        self, x_amz_target: XAmzTargetGetUsageForecastOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUsageForecastErrorBody]:
        """Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time
        period that you select, based on your past usage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetUsageForecast"),
            headers=[
                param[XAmzTargetGetUsageForecastOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_usage_forecast_error_mapper,
            request_options=request_options,
        )
