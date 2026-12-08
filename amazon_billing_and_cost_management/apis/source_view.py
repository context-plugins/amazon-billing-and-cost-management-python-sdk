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
from ..errors.associate_source_views_error import AssociateSourceViewsErrorBody, associate_source_views_error_mapper
from ..errors.disassociate_source_views_error import (
    DisassociateSourceViewsErrorBody,
    disassociate_source_views_error_mapper,
)
from ..errors.list_source_views_for_billing_view_error import (
    ListSourceViewsForBillingViewErrorBody,
    list_source_views_for_billing_view_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_source_view_api import (
    XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr,
)
from ..models.enums.x_amz_target_disassociate_source_views import XAmzTargetDisassociateSourceViewsOrStr
from ..models.enums.x_amz_target_list_source_views_for_billing_view import XAmzTargetListSourceViewsForBillingViewOrStr
from ..server.server import Server


class SourceView:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SourceViewWithRawResponse(client, server, auth)

    def associate_source_views(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates one or more source billing views with an existing billing view. This allows creating aggregate
        billing views that combine data from multiple sources.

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
        return unwrap(self._with_raw_response.associate_source_views(x_amz_target, request_options=request_options))

    def disassociate_source_views(
        self,
        x_amz_target: XAmzTargetDisassociateSourceViewsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between one or more source billing views and an existing billing view. This allows
        modifying the composition of aggregate billing views.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException ConflictException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_source_views(x_amz_target, request_options=request_options))

    def list_source_views_for_billing_view(
        self,
        x_amz_target: XAmzTargetListSourceViewsForBillingViewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the source views (managed Amazon Web Services billing views) associated with the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_source_views_for_billing_view(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SourceViewWithRawResponse:
        return self._with_raw_response


class AsyncSourceView:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSourceViewWithRawResponse(client, server, auth)

    async def associate_source_views(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates one or more source billing views with an existing billing view. This allows creating aggregate
        billing views that combine data from multiple sources.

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
        return unwrap(
            await self._with_raw_response.associate_source_views(x_amz_target, request_options=request_options)
        )

    async def disassociate_source_views(
        self,
        x_amz_target: XAmzTargetDisassociateSourceViewsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between one or more source billing views and an existing billing view. This allows
        modifying the composition of aggregate billing views.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; ValidationException ConflictException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_source_views(x_amz_target, request_options=request_options)
        )

    async def list_source_views_for_billing_view(
        self,
        x_amz_target: XAmzTargetListSourceViewsForBillingViewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the source views (managed Amazon Web Services billing views) associated with the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_source_views_for_billing_view(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSourceViewWithRawResponse:
        return self._with_raw_response


class SourceViewWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_source_views(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateSourceViewsErrorBody]:
        """Associates one or more source billing views with an existing billing view. This allows creating aggregate
        billing views that combine data from multiple sources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#AssociateSourceViews"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_source_views_error_mapper,
            request_options=request_options,
        )

    def disassociate_source_views(
        self,
        x_amz_target: XAmzTargetDisassociateSourceViewsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateSourceViewsErrorBody]:
        """Removes the association between one or more source billing views and an existing billing view. This allows
        modifying the composition of aggregate billing views.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#DisassociateSourceViews"),
            headers=[
                param[XAmzTargetDisassociateSourceViewsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_source_views_error_mapper,
            request_options=request_options,
        )

    def list_source_views_for_billing_view(
        self,
        x_amz_target: XAmzTargetListSourceViewsForBillingViewOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSourceViewsForBillingViewErrorBody]:
        """Lists the source views (managed Amazon Web Services billing views) associated with the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListSourceViewsForBillingView"
            ),
            headers=[
                param[XAmzTargetListSourceViewsForBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_source_views_for_billing_view_error_mapper,
            request_options=request_options,
        )


class AsyncSourceViewWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_source_views(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateSourceViewsErrorBody]:
        """Associates one or more source billing views with an existing billing view. This allows creating aggregate
        billing views that combine data from multiple sources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#AssociateSourceViews"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceSourceViewApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_source_views_error_mapper,
            request_options=request_options,
        )

    async def disassociate_source_views(
        self,
        x_amz_target: XAmzTargetDisassociateSourceViewsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateSourceViewsErrorBody]:
        """Removes the association between one or more source billing views and an existing billing view. This allows
        modifying the composition of aggregate billing views.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#DisassociateSourceViews"),
            headers=[
                param[XAmzTargetDisassociateSourceViewsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_source_views_error_mapper,
            request_options=request_options,
        )

    async def list_source_views_for_billing_view(
        self,
        x_amz_target: XAmzTargetListSourceViewsForBillingViewOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSourceViewsForBillingViewErrorBody]:
        """Lists the source views (managed Amazon Web Services billing views) associated with the billing view.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListSourceViewsForBillingView"
            ),
            headers=[
                param[XAmzTargetListSourceViewsForBillingViewOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_source_views_for_billing_view_error_mapper,
            request_options=request_options,
        )
