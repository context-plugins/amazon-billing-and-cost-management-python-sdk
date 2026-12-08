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
from ..errors.create_dashboard_error import CreateDashboardErrorBody, create_dashboard_error_mapper
from ..errors.delete_dashboard_error import DeleteDashboardErrorBody, delete_dashboard_error_mapper
from ..errors.get_dashboard_error import GetDashboardErrorBody, get_dashboard_error_mapper
from ..errors.list_dashboards_error import ListDashboardsErrorBody, list_dashboards_error_mapper
from ..errors.update_dashboard_error import UpdateDashboardErrorBody, update_dashboard_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_dashboard_api import (
    XAmzTargetAwsCostExplorerServiceDashboardApiOrStr,
)
from ..models.enums.x_amz_target_delete_dashboard import XAmzTargetDeleteDashboardOrStr
from ..models.enums.x_amz_target_get_dashboard import XAmzTargetGetDashboardOrStr
from ..models.enums.x_amz_target_list_dashboards import XAmzTargetListDashboardsOrStr
from ..models.enums.x_amz_target_update_dashboard import XAmzTargetUpdateDashboardOrStr
from ..server.server import Server


class Dashboard:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DashboardWithRawResponse(client, server, auth)

    def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceDashboardApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom
        widgets or use predefined widgets, arranging them in your preferred layout.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_dashboard(x_amz_target, request_options=request_options))

    def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified dashboard. This action cannot be undone.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_dashboard(x_amz_target, request_options=request_options))

    def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_dashboard(x_amz_target, request_options=request_options))

    def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all dashboards in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_dashboards(x_amz_target, request_options=request_options))

    def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing dashboard's properties, including its name, description, and widget configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_dashboard(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DashboardWithRawResponse:
        return self._with_raw_response


class AsyncDashboard:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDashboardWithRawResponse(client, server, auth)

    async def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceDashboardApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom
        widgets or use predefined widgets, arranging them in your preferred layout.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_dashboard(x_amz_target, request_options=request_options))

    async def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified dashboard. This action cannot be undone.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_dashboard(x_amz_target, request_options=request_options))

    async def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_dashboard(x_amz_target, request_options=request_options))

    async def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of all dashboards in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_dashboards(x_amz_target, request_options=request_options))

    async def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing dashboard's properties, including its name, description, and widget configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_dashboard(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDashboardWithRawResponse:
        return self._with_raw_response


class DashboardWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceDashboardApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDashboardErrorBody]:
        """Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom
        widgets or use predefined widgets, arranging them in your preferred layout.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#CreateDashboard"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceDashboardApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_dashboard_error_mapper,
            request_options=request_options,
        )

    def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDashboardErrorBody]:
        """Deletes a specified dashboard. This action cannot be undone.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#DeleteDashboard"),
            headers=[
                param[XAmzTargetDeleteDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_dashboard_error_mapper,
            request_options=request_options,
        )

    def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDashboardErrorBody]:
        """Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#GetDashboard"),
            headers=[
                param[XAmzTargetGetDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_dashboard_error_mapper,
            request_options=request_options,
        )

    def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDashboardsErrorBody]:
        """Returns a list of all dashboards in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#ListDashboards"),
            headers=[
                param[XAmzTargetListDashboardsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_dashboards_error_mapper,
            request_options=request_options,
        )

    def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDashboardErrorBody]:
        """Updates an existing dashboard's properties, including its name, description, and widget configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#UpdateDashboard"),
            headers=[
                param[XAmzTargetUpdateDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_dashboard_error_mapper,
            request_options=request_options,
        )


class AsyncDashboardWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dashboard(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceDashboardApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDashboardErrorBody]:
        """Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom
        widgets or use predefined widgets, arranging them in your preferred layout.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#CreateDashboard"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceDashboardApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_dashboard_error_mapper,
            request_options=request_options,
        )

    async def delete_dashboard(
        self, x_amz_target: XAmzTargetDeleteDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDashboardErrorBody]:
        """Deletes a specified dashboard. This action cannot be undone.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#DeleteDashboard"),
            headers=[
                param[XAmzTargetDeleteDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_dashboard_error_mapper,
            request_options=request_options,
        )

    async def get_dashboard(
        self, x_amz_target: XAmzTargetGetDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDashboardErrorBody]:
        """Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#GetDashboard"),
            headers=[
                param[XAmzTargetGetDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_dashboard_error_mapper,
            request_options=request_options,
        )

    async def list_dashboards(
        self, x_amz_target: XAmzTargetListDashboardsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDashboardsErrorBody]:
        """Returns a list of all dashboards in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#ListDashboards"),
            headers=[
                param[XAmzTargetListDashboardsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_dashboards_error_mapper,
            request_options=request_options,
        )

    async def update_dashboard(
        self, x_amz_target: XAmzTargetUpdateDashboardOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDashboardErrorBody]:
        """Updates an existing dashboard's properties, including its name, description, and widget configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#UpdateDashboard"),
            headers=[
                param[XAmzTargetUpdateDashboardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_dashboard_error_mapper,
            request_options=request_options,
        )
