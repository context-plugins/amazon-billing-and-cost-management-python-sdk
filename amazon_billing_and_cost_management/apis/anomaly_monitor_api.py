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
from ..errors.create_anomaly_monitor2_error import CreateAnomalyMonitor2ErrorBody, create_anomaly_monitor2_error_mapper
from ..errors.delete_anomaly_monitor_error import DeleteAnomalyMonitorErrorBody, delete_anomaly_monitor_error_mapper
from ..errors.get_anomaly_monitors_error import GetAnomalyMonitorsErrorBody, get_anomaly_monitors_error_mapper
from ..errors.update_anomaly_monitor_error import UpdateAnomalyMonitorErrorBody, update_anomaly_monitor_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_anomaly_monitor import XAmzTargetDeleteAnomalyMonitorOrStr
from ..models.enums.x_amz_target_get_anomaly_monitors import XAmzTargetGetAnomalyMonitorsOrStr
from ..models.enums.x_amz_target_update_anomaly_monitor import XAmzTargetUpdateAnomalyMonitorOrStr
from ..server.server import Server


class AnomalyMonitorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnomalyMonitorApiWithRawResponse(client, server, auth)

    def create_anomaly_monitor2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new cost anomaly detection monitor with the requested type and monitor specification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_anomaly_monitor2(x_amz_target, request_options=request_options))

    def delete_anomaly_monitor(
        self, x_amz_target: XAmzTargetDeleteAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a cost anomaly monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_anomaly_monitor(x_amz_target, request_options=request_options))

    def get_anomaly_monitors(
        self, x_amz_target: XAmzTargetGetAnomalyMonitorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException UnknownMonitorException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_anomaly_monitors(x_amz_target, request_options=request_options))

    def update_anomaly_monitor(
        self, x_amz_target: XAmzTargetUpdateAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change
        anomalies detected in the past.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_anomaly_monitor(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AnomalyMonitorApiWithRawResponse:
        return self._with_raw_response


class AsyncAnomalyMonitorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnomalyMonitorApiWithRawResponse(client, server, auth)

    async def create_anomaly_monitor2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new cost anomaly detection monitor with the requested type and monitor specification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_anomaly_monitor2(x_amz_target, request_options=request_options)
        )

    async def delete_anomaly_monitor(
        self,
        x_amz_target: XAmzTargetDeleteAnomalyMonitorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cost anomaly monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_anomaly_monitor(x_amz_target, request_options=request_options)
        )

    async def get_anomaly_monitors(
        self,
        x_amz_target: XAmzTargetGetAnomalyMonitorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException UnknownMonitorException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_anomaly_monitors(x_amz_target, request_options=request_options))

    async def update_anomaly_monitor(
        self,
        x_amz_target: XAmzTargetUpdateAnomalyMonitorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change
        anomalies detected in the past.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_anomaly_monitor(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAnomalyMonitorApiWithRawResponse:
        return self._with_raw_response


class AnomalyMonitorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_anomaly_monitor2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAnomalyMonitor2ErrorBody]:
        """Creates a new cost anomaly detection monitor with the requested type and monitor specification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAnomalyMonitor"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_anomaly_monitor2_error_mapper,
            request_options=request_options,
        )

    def delete_anomaly_monitor(
        self, x_amz_target: XAmzTargetDeleteAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteAnomalyMonitorErrorBody]:
        """Deletes a cost anomaly monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAnomalyMonitor"),
            headers=[
                param[XAmzTargetDeleteAnomalyMonitorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_anomaly_monitor_error_mapper,
            request_options=request_options,
        )

    def get_anomaly_monitors(
        self, x_amz_target: XAmzTargetGetAnomalyMonitorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAnomalyMonitorsErrorBody]:
        """Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnomalyMonitors"),
            headers=[
                param[XAmzTargetGetAnomalyMonitorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_anomaly_monitors_error_mapper,
            request_options=request_options,
        )

    def update_anomaly_monitor(
        self, x_amz_target: XAmzTargetUpdateAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAnomalyMonitorErrorBody]:
        """Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change
        anomalies detected in the past.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAnomalyMonitor"),
            headers=[
                param[XAmzTargetUpdateAnomalyMonitorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_anomaly_monitor_error_mapper,
            request_options=request_options,
        )


class AsyncAnomalyMonitorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_anomaly_monitor2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAnomalyMonitor2ErrorBody]:
        """Creates a new cost anomaly detection monitor with the requested type and monitor specification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAnomalyMonitor"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_anomaly_monitor2_error_mapper,
            request_options=request_options,
        )

    async def delete_anomaly_monitor(
        self,
        x_amz_target: XAmzTargetDeleteAnomalyMonitorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnomalyMonitorErrorBody]:
        """Deletes a cost anomaly monitor.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAnomalyMonitor"),
            headers=[
                param[XAmzTargetDeleteAnomalyMonitorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_anomaly_monitor_error_mapper,
            request_options=request_options,
        )

    async def get_anomaly_monitors(
        self,
        x_amz_target: XAmzTargetGetAnomalyMonitorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAnomalyMonitorsErrorBody]:
        """Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnomalyMonitors"),
            headers=[
                param[XAmzTargetGetAnomalyMonitorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_anomaly_monitors_error_mapper,
            request_options=request_options,
        )

    async def update_anomaly_monitor(
        self,
        x_amz_target: XAmzTargetUpdateAnomalyMonitorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAnomalyMonitorErrorBody]:
        """Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change
        anomalies detected in the past.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAnomalyMonitor"),
            headers=[
                param[XAmzTargetUpdateAnomalyMonitorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_anomaly_monitor_error_mapper,
            request_options=request_options,
        )
