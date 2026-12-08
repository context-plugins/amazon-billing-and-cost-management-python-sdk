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
from ..errors.create_subscriber_error import CreateSubscriberErrorBody, create_subscriber_error_mapper
from ..errors.delete_subscriber_error import DeleteSubscriberErrorBody, delete_subscriber_error_mapper
from ..errors.describe_subscribers_for_notification_error import (
    DescribeSubscribersForNotificationErrorBody,
    describe_subscribers_for_notification_error_mapper,
)
from ..errors.update_subscriber_error import UpdateSubscriberErrorBody, update_subscriber_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_subscriber_api import (
    XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr,
)
from ..models.enums.x_amz_target_delete_subscriber import XAmzTargetDeleteSubscriberOrStr
from ..models.enums.x_amz_target_describe_subscribers_for_notification import (
    XAmzTargetDescribeSubscribersForNotificationOrStr,
)
from ..models.enums.x_amz_target_update_subscriber import XAmzTargetUpdateSubscriberOrStr
from ..server.server import Server


class SubscriberApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriberApiWithRawResponse(client, server, auth)

    def create_subscriber(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subscriber. You must create the associated budget and notification before you create the
        subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException CreationLimitExceededException DuplicateRecordException
                InternalErrorException InvalidParameterException; ThrottlingException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_subscriber(x_amz_target, request_options=request_options))

    def delete_subscriber(
        self, x_amz_target: XAmzTargetDeleteSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a subscriber. Deleting the last subscriber to a notification also deletes the notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_subscriber(x_amz_target, request_options=request_options))

    def describe_subscribers_for_notification(
        self,
        x_amz_target: XAmzTargetDescribeSubscribersForNotificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the subscribers that are associated with a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; ThrottlingException InternalErrorException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_subscribers_for_notification(x_amz_target, request_options=request_options)
        )

    def update_subscriber(
        self, x_amz_target: XAmzTargetUpdateSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateRecordException InternalErrorException InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_subscriber(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SubscriberApiWithRawResponse:
        return self._with_raw_response


class AsyncSubscriberApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriberApiWithRawResponse(client, server, auth)

    async def create_subscriber(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a subscriber. You must create the associated budget and notification before you create the
        subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException CreationLimitExceededException DuplicateRecordException
                InternalErrorException InvalidParameterException; ThrottlingException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_subscriber(x_amz_target, request_options=request_options))

    async def delete_subscriber(
        self, x_amz_target: XAmzTargetDeleteSubscriberOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a subscriber. Deleting the last subscriber to a notification also deletes the notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_subscriber(x_amz_target, request_options=request_options))

    async def describe_subscribers_for_notification(
        self,
        x_amz_target: XAmzTargetDescribeSubscribersForNotificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the subscribers that are associated with a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; ThrottlingException InternalErrorException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_subscribers_for_notification(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_subscriber(
        self, x_amz_target: XAmzTargetUpdateSubscriberOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateRecordException InternalErrorException InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_subscriber(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSubscriberApiWithRawResponse:
        return self._with_raw_response


class SubscriberApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_subscriber(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSubscriberErrorBody]:
        """Creates a subscriber. You must create the associated budget and notification before you create the
        subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateSubscriber"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_subscriber_error_mapper,
            request_options=request_options,
        )

    def delete_subscriber(
        self, x_amz_target: XAmzTargetDeleteSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSubscriberErrorBody]:
        """Deletes a subscriber. Deleting the last subscriber to a notification also deletes the notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteSubscriber"),
            headers=[
                param[XAmzTargetDeleteSubscriberOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_subscriber_error_mapper,
            request_options=request_options,
        )

    def describe_subscribers_for_notification(
        self,
        x_amz_target: XAmzTargetDescribeSubscribersForNotificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSubscribersForNotificationErrorBody]:
        """Lists the subscribers that are associated with a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeSubscribersForNotification"
            ),
            headers=[
                param[XAmzTargetDescribeSubscribersForNotificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_subscribers_for_notification_error_mapper,
            request_options=request_options,
        )

    def update_subscriber(
        self, x_amz_target: XAmzTargetUpdateSubscriberOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSubscriberErrorBody]:
        """Updates a subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateSubscriber"),
            headers=[
                param[XAmzTargetUpdateSubscriberOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_subscriber_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriberApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_subscriber(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSubscriberErrorBody]:
        """Creates a subscriber. You must create the associated budget and notification before you create the
        subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateSubscriber"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceSubscriberApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_subscriber_error_mapper,
            request_options=request_options,
        )

    async def delete_subscriber(
        self, x_amz_target: XAmzTargetDeleteSubscriberOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSubscriberErrorBody]:
        """Deletes a subscriber. Deleting the last subscriber to a notification also deletes the notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteSubscriber"),
            headers=[
                param[XAmzTargetDeleteSubscriberOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_subscriber_error_mapper,
            request_options=request_options,
        )

    async def describe_subscribers_for_notification(
        self,
        x_amz_target: XAmzTargetDescribeSubscribersForNotificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeSubscribersForNotificationErrorBody]:
        """Lists the subscribers that are associated with a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeSubscribersForNotification"
            ),
            headers=[
                param[XAmzTargetDescribeSubscribersForNotificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_subscribers_for_notification_error_mapper,
            request_options=request_options,
        )

    async def update_subscriber(
        self, x_amz_target: XAmzTargetUpdateSubscriberOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSubscriberErrorBody]:
        """Updates a subscriber.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateSubscriber"),
            headers=[
                param[XAmzTargetUpdateSubscriberOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_subscriber_error_mapper,
            request_options=request_options,
        )
