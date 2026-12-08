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
from ..errors.create_notification_error import CreateNotificationErrorBody, create_notification_error_mapper
from ..errors.delete_notification_error import DeleteNotificationErrorBody, delete_notification_error_mapper
from ..errors.describe_notifications_for_budget_error import (
    DescribeNotificationsForBudgetErrorBody,
    describe_notifications_for_budget_error_mapper,
)
from ..errors.update_notification_error import UpdateNotificationErrorBody, update_notification_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_notifications_api import (
    XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr,
)
from ..models.enums.x_amz_target_delete_notification import XAmzTargetDeleteNotificationOrStr
from ..models.enums.x_amz_target_describe_notifications_for_budget import XAmzTargetDescribeNotificationsForBudgetOrStr
from ..models.enums.x_amz_target_update_notification import XAmzTargetUpdateNotificationOrStr
from ..server.server import Server


class Notifications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NotificationsWithRawResponse(client, server, auth)

    def create_notification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a notification. You must create the budget before you create the associated notification.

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
        return unwrap(self._with_raw_response.create_notification(x_amz_target, request_options=request_options))

    def delete_notification(
        self, x_amz_target: XAmzTargetDeleteNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a notification. Deleting a notification also deletes the subscribers that are associated with the
        notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_notification(x_amz_target, request_options=request_options))

    def describe_notifications_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeNotificationsForBudgetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the notifications that are associated with a budget.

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
            self._with_raw_response.describe_notifications_for_budget(x_amz_target, request_options=request_options)
        )

    def update_notification(
        self, x_amz_target: XAmzTargetUpdateNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateRecordException InternalErrorException InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_notification(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> NotificationsWithRawResponse:
        return self._with_raw_response


class AsyncNotifications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNotificationsWithRawResponse(client, server, auth)

    async def create_notification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a notification. You must create the budget before you create the associated notification.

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
        return unwrap(await self._with_raw_response.create_notification(x_amz_target, request_options=request_options))

    async def delete_notification(
        self,
        x_amz_target: XAmzTargetDeleteNotificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a notification. Deleting a notification also deletes the subscribers that are associated with the
        notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_notification(x_amz_target, request_options=request_options))

    async def describe_notifications_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeNotificationsForBudgetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the notifications that are associated with a budget.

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
            await self._with_raw_response.describe_notifications_for_budget(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_notification(
        self,
        x_amz_target: XAmzTargetUpdateNotificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateRecordException InternalErrorException InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_notification(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNotificationsWithRawResponse:
        return self._with_raw_response


class NotificationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_notification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateNotificationErrorBody]:
        """Creates a notification. You must create the budget before you create the associated notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateNotification"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_notification_error_mapper,
            request_options=request_options,
        )

    def delete_notification(
        self, x_amz_target: XAmzTargetDeleteNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteNotificationErrorBody]:
        """Deletes a notification. Deleting a notification also deletes the subscribers that are associated with the
        notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteNotification"),
            headers=[
                param[XAmzTargetDeleteNotificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_notification_error_mapper,
            request_options=request_options,
        )

    def describe_notifications_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeNotificationsForBudgetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeNotificationsForBudgetErrorBody]:
        """Lists the notifications that are associated with a budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeNotificationsForBudget"
            ),
            headers=[
                param[XAmzTargetDescribeNotificationsForBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_notifications_for_budget_error_mapper,
            request_options=request_options,
        )

    def update_notification(
        self, x_amz_target: XAmzTargetUpdateNotificationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateNotificationErrorBody]:
        """Updates a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateNotification"),
            headers=[
                param[XAmzTargetUpdateNotificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_notification_error_mapper,
            request_options=request_options,
        )


class AsyncNotificationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_notification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateNotificationErrorBody]:
        """Creates a notification. You must create the budget before you create the associated notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateNotification"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceNotificationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_notification_error_mapper,
            request_options=request_options,
        )

    async def delete_notification(
        self,
        x_amz_target: XAmzTargetDeleteNotificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteNotificationErrorBody]:
        """Deletes a notification. Deleting a notification also deletes the subscribers that are associated with the
        notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteNotification"),
            headers=[
                param[XAmzTargetDeleteNotificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_notification_error_mapper,
            request_options=request_options,
        )

    async def describe_notifications_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeNotificationsForBudgetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeNotificationsForBudgetErrorBody]:
        """Lists the notifications that are associated with a budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeNotificationsForBudget"
            ),
            headers=[
                param[XAmzTargetDescribeNotificationsForBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_notifications_for_budget_error_mapper,
            request_options=request_options,
        )

    async def update_notification(
        self,
        x_amz_target: XAmzTargetUpdateNotificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateNotificationErrorBody]:
        """Updates a notification.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateNotification"),
            headers=[
                param[XAmzTargetUpdateNotificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_notification_error_mapper,
            request_options=request_options,
        )
