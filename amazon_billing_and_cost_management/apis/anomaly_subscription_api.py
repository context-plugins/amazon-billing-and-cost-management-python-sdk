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
from ..errors.create_anomaly_subscription2_error import (
    CreateAnomalySubscription2ErrorBody,
    create_anomaly_subscription2_error_mapper,
)
from ..errors.delete_anomaly_subscription_error import (
    DeleteAnomalySubscriptionErrorBody,
    delete_anomaly_subscription_error_mapper,
)
from ..errors.get_anomaly_subscriptions_error import (
    GetAnomalySubscriptionsErrorBody,
    get_anomaly_subscriptions_error_mapper,
)
from ..errors.update_anomaly_subscription_error import (
    UpdateAnomalySubscriptionErrorBody,
    update_anomaly_subscription_error_mapper,
)
from ..models.enums.x_amz_target_create_anomaly_subscription import XAmzTargetCreateAnomalySubscriptionOrStr
from ..models.enums.x_amz_target_delete_anomaly_subscription import XAmzTargetDeleteAnomalySubscriptionOrStr
from ..models.enums.x_amz_target_get_anomaly_subscriptions import XAmzTargetGetAnomalySubscriptionsOrStr
from ..models.enums.x_amz_target_update_anomaly_subscription import XAmzTargetUpdateAnomalySubscriptionOrStr
from ..server.server import Server


class AnomalySubscriptionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AnomalySubscriptionApiWithRawResponse(client, server, auth)

    def create_anomaly_subscription2(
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
            self._with_raw_response.create_anomaly_subscription2(x_amz_target, request_options=request_options)
        )

    def delete_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetDeleteAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cost anomaly subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownSubscriptionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_anomaly_subscription(x_amz_target, request_options=request_options)
        )

    def get_anomaly_subscriptions(
        self,
        x_amz_target: XAmzTargetGetAnomalySubscriptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException UnknownSubscriptionException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_anomaly_subscriptions(x_amz_target, request_options=request_options))

    def update_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetUpdateAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are
        unchanged. The JSON below describes the generic construct for each type. See Request Parameters for possible
        values as they apply to AnomalySubscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException; UnknownSubscriptionException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_anomaly_subscription(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AnomalySubscriptionApiWithRawResponse:
        return self._with_raw_response


class AsyncAnomalySubscriptionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAnomalySubscriptionApiWithRawResponse(client, server, auth)

    async def create_anomaly_subscription2(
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
            await self._with_raw_response.create_anomaly_subscription2(x_amz_target, request_options=request_options)
        )

    async def delete_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetDeleteAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cost anomaly subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownSubscriptionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_anomaly_subscription(x_amz_target, request_options=request_options)
        )

    async def get_anomaly_subscriptions(
        self,
        x_amz_target: XAmzTargetGetAnomalySubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException UnknownSubscriptionException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_anomaly_subscriptions(x_amz_target, request_options=request_options)
        )

    async def update_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetUpdateAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are
        unchanged. The JSON below describes the generic construct for each type. See Request Parameters for possible
        values as they apply to AnomalySubscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException UnknownMonitorException; UnknownSubscriptionException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_anomaly_subscription(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAnomalySubscriptionApiWithRawResponse:
        return self._with_raw_response


class AnomalySubscriptionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_anomaly_subscription2(
        self,
        x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAnomalySubscription2ErrorBody]:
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
            error_mapper=create_anomaly_subscription2_error_mapper,
            request_options=request_options,
        )

    def delete_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetDeleteAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnomalySubscriptionErrorBody]:
        """Deletes a cost anomaly subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAnomalySubscription"),
            headers=[
                param[XAmzTargetDeleteAnomalySubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_anomaly_subscription_error_mapper,
            request_options=request_options,
        )

    def get_anomaly_subscriptions(
        self,
        x_amz_target: XAmzTargetGetAnomalySubscriptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAnomalySubscriptionsErrorBody]:
        """Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnomalySubscriptions"),
            headers=[
                param[XAmzTargetGetAnomalySubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_anomaly_subscriptions_error_mapper,
            request_options=request_options,
        )

    def update_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetUpdateAnomalySubscriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAnomalySubscriptionErrorBody]:
        """Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are
        unchanged. The JSON below describes the generic construct for each type. See Request Parameters for possible
        values as they apply to AnomalySubscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAnomalySubscription"),
            headers=[
                param[XAmzTargetUpdateAnomalySubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_anomaly_subscription_error_mapper,
            request_options=request_options,
        )


class AsyncAnomalySubscriptionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_anomaly_subscription2(
        self,
        x_amz_target: XAmzTargetCreateAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAnomalySubscription2ErrorBody]:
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
            error_mapper=create_anomaly_subscription2_error_mapper,
            request_options=request_options,
        )

    async def delete_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetDeleteAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAnomalySubscriptionErrorBody]:
        """Deletes a cost anomaly subscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAnomalySubscription"),
            headers=[
                param[XAmzTargetDeleteAnomalySubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_anomaly_subscription_error_mapper,
            request_options=request_options,
        )

    async def get_anomaly_subscriptions(
        self,
        x_amz_target: XAmzTargetGetAnomalySubscriptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAnomalySubscriptionsErrorBody]:
        """Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly
        monitor Amazon Resource Names (ARNs).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAnomalySubscriptions"),
            headers=[
                param[XAmzTargetGetAnomalySubscriptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_anomaly_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def update_anomaly_subscription(
        self,
        x_amz_target: XAmzTargetUpdateAnomalySubscriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAnomalySubscriptionErrorBody]:
        """Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are
        unchanged. The JSON below describes the generic construct for each type. See Request Parameters for possible
        values as they apply to AnomalySubscription.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAnomalySubscription"),
            headers=[
                param[XAmzTargetUpdateAnomalySubscriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_anomaly_subscription_error_mapper,
            request_options=request_options,
        )
