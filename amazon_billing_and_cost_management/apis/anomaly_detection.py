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
from ..errors.create_anomaly_monitor_error import CreateAnomalyMonitorErrorBody, create_anomaly_monitor_error_mapper
from ..errors.create_anomaly_subscription_error import (
    CreateAnomalySubscriptionErrorBody,
    create_anomaly_subscription_error_mapper,
)
from ..errors.get_anomalies_error import GetAnomaliesErrorBody, get_anomalies_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_anomaly_subscription import XAmzTargetCreateAnomalySubscriptionOrStr
from ..models.enums.x_amz_target_get_anomalies import XAmzTargetGetAnomaliesOrStr
from ..server.server import Server


class AnomalyDetection:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnomalyDetectionWithRawResponse(client, server, auth)

    def create_anomaly_monitor(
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
        return unwrap(self._with_raw_response.create_anomaly_monitor(x_amz_target, request_options=request_options))

    def create_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define
        subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a
        time frequency for receiving notifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_anomaly_subscription(x_amz_target, request_options=request_options)
        )

    def get_anomalies(
        self, x_amz_target: XAmzTargetGetAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves all of the cost anomalies detected on your account during the time period that's specified by the
        DateInterval object. Anomalies are available for up to 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_anomalies(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AnomalyDetectionWithRawResponse:
        return self._with_raw_response


class AsyncAnomalyDetection:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnomalyDetectionWithRawResponse(client, server, auth)

    async def create_anomaly_monitor(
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
            await self._with_raw_response.create_anomaly_monitor(x_amz_target, request_options=request_options)
        )

    async def create_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define
        subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a
        time frequency for receiving notifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_anomaly_subscription(x_amz_target, request_options=request_options)
        )

    async def get_anomalies(
        self, x_amz_target: XAmzTargetGetAnomaliesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves all of the cost anomalies detected on your account during the time period that's specified by the
        DateInterval object. Anomalies are available for up to 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_anomalies(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAnomalyDetectionWithRawResponse:
        return self._with_raw_response


class AnomalyDetectionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_anomaly_monitor(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAnomalyMonitorErrorBody]:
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
            error_mapper=create_anomaly_monitor_error_mapper,
            request_options=request_options,
        )

    def create_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAnomalySubscriptionErrorBody]:
        """Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define
        subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a
        time frequency for receiving notifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAnomalySubscription"),
            headers=[
                param[XAmzTargetCreateAnomalySubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_anomaly_subscription_error_mapper,
            request_options=request_options,
        )

    def get_anomalies(
        self, x_amz_target: XAmzTargetGetAnomaliesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAnomaliesErrorBody]:
        """Retrieves all of the cost anomalies detected on your account during the time period that's specified by the
        DateInterval object. Anomalies are available for up to 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnomalies"),
            headers=[
                param[XAmzTargetGetAnomaliesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_anomalies_error_mapper,
            request_options=request_options,
        )


class AsyncAnomalyDetectionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_anomaly_monitor(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateAnomalyMonitorErrorBody]:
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
            error_mapper=create_anomaly_monitor_error_mapper,
            request_options=request_options,
        )

    async def create_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAnomalySubscriptionErrorBody]:
        """Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define
        subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a
        time frequency for receiving notifications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAnomalySubscription"),
            headers=[
                param[XAmzTargetCreateAnomalySubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_anomaly_subscription_error_mapper,
            request_options=request_options,
        )

    async def get_anomalies(
        self, x_amz_target: XAmzTargetGetAnomaliesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAnomaliesErrorBody]:
        """Retrieves all of the cost anomalies detected on your account during the time period that's specified by the
        DateInterval object. Anomalies are available for up to 90 days.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnomalies"),
            headers=[
                param[XAmzTargetGetAnomaliesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_anomalies_error_mapper,
            request_options=request_options,
        )
