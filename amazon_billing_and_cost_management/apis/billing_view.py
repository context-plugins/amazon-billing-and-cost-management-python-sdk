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
from ..errors.create_billing_view_error import CreateBillingViewErrorBody, create_billing_view_error_mapper
from ..errors.delete_billing_view_error import DeleteBillingViewErrorBody, delete_billing_view_error_mapper
from ..errors.get_billing_view_error import GetBillingViewErrorBody, get_billing_view_error_mapper
from ..errors.list_billing_views_error import ListBillingViewsErrorBody, list_billing_views_error_mapper
from ..errors.update_billing_view_error import UpdateBillingViewErrorBody, update_billing_view_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_billing_view_api import (
    XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr,
)
from ..models.enums.x_amz_target_delete_billing_view import XAmzTargetDeleteBillingViewOrStr
from ..models.enums.x_amz_target_get_billing_view import XAmzTargetGetBillingViewOrStr
from ..models.enums.x_amz_target_list_billing_views import XAmzTargetListBillingViewsOrStr
from ..models.enums.x_amz_target_update_billing_view import XAmzTargetUpdateBillingViewOrStr
from ..server.server import Server


class BillingView:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BillingViewWithRawResponse(client, server, auth)

    def create_billing_view(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a billing view with the specified billing view attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException ConflictException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_billing_view(x_amz_target, request_options=request_options))

    def delete_billing_view(
        self, x_amz_target: XAmzTargetDeleteBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_billing_view(x_amz_target, request_options=request_options))

    def get_billing_view(
        self, x_amz_target: XAmzTargetGetBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata associated to the specified billing view ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_billing_view(x_amz_target, request_options=request_options))

    def list_billing_views(
        self, x_amz_target: XAmzTargetListBillingViewsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the billing views available for a given time period. Every Amazon Web Services account has a unique
        PRIMARY billing view that represents the billing data available by default. Accounts that use Billing Conductor
        also have BILLING_GROUP billing views representing pro forma costs associated with each created billing group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_billing_views(x_amz_target, request_options=request_options))

    def update_billing_view(
        self, x_amz_target: XAmzTargetUpdateBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """An API to update the attributes of the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException ConflictException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_billing_view(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BillingViewWithRawResponse:
        return self._with_raw_response


class AsyncBillingView:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBillingViewWithRawResponse(client, server, auth)

    async def create_billing_view(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a billing view with the specified billing view attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException ConflictException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_billing_view(x_amz_target, request_options=request_options))

    async def delete_billing_view(
        self,
        x_amz_target: XAmzTargetDeleteBillingViewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_billing_view(x_amz_target, request_options=request_options))

    async def get_billing_view(
        self, x_amz_target: XAmzTargetGetBillingViewOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata associated to the specified billing view ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_billing_view(x_amz_target, request_options=request_options))

    async def list_billing_views(
        self, x_amz_target: XAmzTargetListBillingViewsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the billing views available for a given time period. Every Amazon Web Services account has a unique
        PRIMARY billing view that represents the billing data available by default. Accounts that use Billing Conductor
        also have BILLING_GROUP billing views representing pro forma costs associated with each created billing group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_billing_views(x_amz_target, request_options=request_options))

    async def update_billing_view(
        self,
        x_amz_target: XAmzTargetUpdateBillingViewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """An API to update the attributes of the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException ConflictException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_billing_view(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBillingViewWithRawResponse:
        return self._with_raw_response


class BillingViewWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_billing_view(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBillingViewErrorBody]:
        """Creates a billing view with the specified billing view attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#CreateBillingView"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_billing_view_error_mapper,
            request_options=request_options,
        )

    def delete_billing_view(
        self, x_amz_target: XAmzTargetDeleteBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBillingViewErrorBody]:
        """Deletes the specified billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#DeleteBillingView"),
            headers=[
                param[XAmzTargetDeleteBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_billing_view_error_mapper,
            request_options=request_options,
        )

    def get_billing_view(
        self, x_amz_target: XAmzTargetGetBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillingViewErrorBody]:
        """Returns the metadata associated to the specified billing view ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetBillingView"),
            headers=[
                param[XAmzTargetGetBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_billing_view_error_mapper,
            request_options=request_options,
        )

    def list_billing_views(
        self, x_amz_target: XAmzTargetListBillingViewsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBillingViewsErrorBody]:
        """Lists the billing views available for a given time period. Every Amazon Web Services account has a unique
        PRIMARY billing view that represents the billing data available by default. Accounts that use Billing Conductor
        also have BILLING_GROUP billing views representing pro forma costs associated with each created billing group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#ListBillingViews"),
            headers=[
                param[XAmzTargetListBillingViewsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_billing_views_error_mapper,
            request_options=request_options,
        )

    def update_billing_view(
        self, x_amz_target: XAmzTargetUpdateBillingViewOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBillingViewErrorBody]:
        """An API to update the attributes of the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#UpdateBillingView"),
            headers=[
                param[XAmzTargetUpdateBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_billing_view_error_mapper,
            request_options=request_options,
        )


class AsyncBillingViewWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_billing_view(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBillingViewErrorBody]:
        """Creates a billing view with the specified billing view attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#CreateBillingView"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_billing_view_error_mapper,
            request_options=request_options,
        )

    async def delete_billing_view(
        self,
        x_amz_target: XAmzTargetDeleteBillingViewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBillingViewErrorBody]:
        """Deletes the specified billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#DeleteBillingView"),
            headers=[
                param[XAmzTargetDeleteBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_billing_view_error_mapper,
            request_options=request_options,
        )

    async def get_billing_view(
        self, x_amz_target: XAmzTargetGetBillingViewOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillingViewErrorBody]:
        """Returns the metadata associated to the specified billing view ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#GetBillingView"),
            headers=[
                param[XAmzTargetGetBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_billing_view_error_mapper,
            request_options=request_options,
        )

    async def list_billing_views(
        self, x_amz_target: XAmzTargetListBillingViewsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBillingViewsErrorBody]:
        """Lists the billing views available for a given time period. Every Amazon Web Services account has a unique
        PRIMARY billing view that represents the billing data available by default. Accounts that use Billing Conductor
        also have BILLING_GROUP billing views representing pro forma costs associated with each created billing group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#ListBillingViews"),
            headers=[
                param[XAmzTargetListBillingViewsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_billing_views_error_mapper,
            request_options=request_options,
        )

    async def update_billing_view(
        self,
        x_amz_target: XAmzTargetUpdateBillingViewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBillingViewErrorBody]:
        """An API to update the attributes of the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#UpdateBillingView"),
            headers=[
                param[XAmzTargetUpdateBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_billing_view_error_mapper,
            request_options=request_options,
        )
