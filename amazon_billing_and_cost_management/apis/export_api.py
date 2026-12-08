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
from ..errors.create_export_error import CreateExportErrorBody, create_export_error_mapper
from ..errors.delete_export_error import DeleteExportErrorBody, delete_export_error_mapper
from ..errors.get_export_error import GetExportErrorBody, get_export_error_mapper
from ..errors.list_exports_error import ListExportsErrorBody, list_exports_error_mapper
from ..errors.update_export_error import UpdateExportErrorBody, update_export_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_export_api import (
    XAmzTargetAwsCostExplorerServiceExportApiOrStr,
)
from ..models.enums.x_amz_target_delete_export import XAmzTargetDeleteExportOrStr
from ..models.enums.x_amz_target_get_export import XAmzTargetGetExportOrStr
from ..models.enums.x_amz_target_list_exports import XAmzTargetListExportsOrStr
from ..models.enums.x_amz_target_update_export import XAmzTargetUpdateExportOrStr
from ..server.server import Server


class ExportApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExportApiWithRawResponse(client, server, auth)

    def create_export(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceExportApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data export and specifies the data query, the delivery preference, and any optional resource tags.
        A DataQuery consists of both a QueryStatement and TableConfigurations. The QueryStatement is an SQL statement.
        Data Exports only supports a limited subset of the SQL syntax. For more information on the SQL syntax that is
        supported, see Data query. To view the available tables and columns, see the Data Exports table dictionary. The
        TableConfigurations is a collection of specified TableProperties for the table being queried in the
        QueryStatement. TableProperties are additional configurations you can provide to change the data and schema of a
        table. Each table can have different TableProperties. However, tables are not required to have any
        TableProperties. Each table property has a default value that it assumes if not specified. For more information
        on table configurations, see Data query. To view the table properties available for each table, see the Data
        Exports table dictionary or use the ListTables API to get a response of all tables and their available
        properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_export(x_amz_target, request_options=request_options))

    def delete_export(
        self, x_amz_target: XAmzTargetDeleteExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_export(x_amz_target, request_options=request_options))

    def get_export(
        self, x_amz_target: XAmzTargetGetExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Views the definition of an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_export(x_amz_target, request_options=request_options))

    def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all data export definitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_exports(x_amz_target, request_options=request_options))

    def update_export(
        self, x_amz_target: XAmzTargetUpdateExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing data export by overwriting all export parameters. All export parameters must be provided
        in the UpdateExport request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_export(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ExportApiWithRawResponse:
        return self._with_raw_response


class AsyncExportApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExportApiWithRawResponse(client, server, auth)

    async def create_export(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceExportApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a data export and specifies the data query, the delivery preference, and any optional resource tags.
        A DataQuery consists of both a QueryStatement and TableConfigurations. The QueryStatement is an SQL statement.
        Data Exports only supports a limited subset of the SQL syntax. For more information on the SQL syntax that is
        supported, see Data query. To view the available tables and columns, see the Data Exports table dictionary. The
        TableConfigurations is a collection of specified TableProperties for the table being queried in the
        QueryStatement. TableProperties are additional configurations you can provide to change the data and schema of a
        table. Each table can have different TableProperties. However, tables are not required to have any
        TableProperties. Each table property has a default value that it assumes if not specified. For more information
        on table configurations, see Data query. To view the table properties available for each table, see the Data
        Exports table dictionary or use the ListTables API to get a response of all tables and their available
        properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_export(x_amz_target, request_options=request_options))

    async def delete_export(
        self, x_amz_target: XAmzTargetDeleteExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_export(x_amz_target, request_options=request_options))

    async def get_export(
        self, x_amz_target: XAmzTargetGetExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Views the definition of an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_export(x_amz_target, request_options=request_options))

    async def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all data export definitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_exports(x_amz_target, request_options=request_options))

    async def update_export(
        self, x_amz_target: XAmzTargetUpdateExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing data export by overwriting all export parameters. All export parameters must be provided
        in the UpdateExport request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_export(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExportApiWithRawResponse:
        return self._with_raw_response


class ExportApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_export(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceExportApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExportErrorBody]:
        """Creates a data export and specifies the data query, the delivery preference, and any optional resource tags.
        A DataQuery consists of both a QueryStatement and TableConfigurations. The QueryStatement is an SQL statement.
        Data Exports only supports a limited subset of the SQL syntax. For more information on the SQL syntax that is
        supported, see Data query. To view the available tables and columns, see the Data Exports table dictionary. The
        TableConfigurations is a collection of specified TableProperties for the table being queried in the
        QueryStatement. TableProperties are additional configurations you can provide to change the data and schema of a
        table. Each table can have different TableProperties. However, tables are not required to have any
        TableProperties. Each table property has a default value that it assumes if not specified. For more information
        on table configurations, see Data query. To view the table properties available for each table, see the Data
        Exports table dictionary or use the ListTables API to get a response of all tables and their available
        properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#CreateExport"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceExportApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_export_error_mapper,
            request_options=request_options,
        )

    def delete_export(
        self, x_amz_target: XAmzTargetDeleteExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteExportErrorBody]:
        """Deletes an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#DeleteExport"),
            headers=[
                param[XAmzTargetDeleteExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_export_error_mapper,
            request_options=request_options,
        )

    def get_export(
        self, x_amz_target: XAmzTargetGetExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetExportErrorBody]:
        """Views the definition of an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#GetExport"),
            headers=[
                param[XAmzTargetGetExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_export_error_mapper,
            request_options=request_options,
        )

    def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExportsErrorBody]:
        """Lists all data export definitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#ListExports"),
            headers=[
                param[XAmzTargetListExportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_exports_error_mapper,
            request_options=request_options,
        )

    def update_export(
        self, x_amz_target: XAmzTargetUpdateExportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateExportErrorBody]:
        """Updates an existing data export by overwriting all export parameters. All export parameters must be provided
        in the UpdateExport request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#UpdateExport"),
            headers=[
                param[XAmzTargetUpdateExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_export_error_mapper,
            request_options=request_options,
        )


class AsyncExportApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_export(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceExportApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateExportErrorBody]:
        """Creates a data export and specifies the data query, the delivery preference, and any optional resource tags.
        A DataQuery consists of both a QueryStatement and TableConfigurations. The QueryStatement is an SQL statement.
        Data Exports only supports a limited subset of the SQL syntax. For more information on the SQL syntax that is
        supported, see Data query. To view the available tables and columns, see the Data Exports table dictionary. The
        TableConfigurations is a collection of specified TableProperties for the table being queried in the
        QueryStatement. TableProperties are additional configurations you can provide to change the data and schema of a
        table. Each table can have different TableProperties. However, tables are not required to have any
        TableProperties. Each table property has a default value that it assumes if not specified. For more information
        on table configurations, see Data query. To view the table properties available for each table, see the Data
        Exports table dictionary or use the ListTables API to get a response of all tables and their available
        properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#CreateExport"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceExportApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_export_error_mapper,
            request_options=request_options,
        )

    async def delete_export(
        self, x_amz_target: XAmzTargetDeleteExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteExportErrorBody]:
        """Deletes an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#DeleteExport"),
            headers=[
                param[XAmzTargetDeleteExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_export_error_mapper,
            request_options=request_options,
        )

    async def get_export(
        self, x_amz_target: XAmzTargetGetExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetExportErrorBody]:
        """Views the definition of an existing data export.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#GetExport"),
            headers=[
                param[XAmzTargetGetExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_export_error_mapper,
            request_options=request_options,
        )

    async def list_exports(
        self, x_amz_target: XAmzTargetListExportsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListExportsErrorBody]:
        """Lists all data export definitions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#ListExports"),
            headers=[
                param[XAmzTargetListExportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_exports_error_mapper,
            request_options=request_options,
        )

    async def update_export(
        self, x_amz_target: XAmzTargetUpdateExportOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateExportErrorBody]:
        """Updates an existing data export by overwriting all export parameters. All export parameters must be provided
        in the UpdateExport request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_export_api("/#UpdateExport"),
            headers=[
                param[XAmzTargetUpdateExportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_export_error_mapper,
            request_options=request_options,
        )
