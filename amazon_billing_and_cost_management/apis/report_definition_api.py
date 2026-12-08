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
from ..errors.delete_report_definition_error import (
    DeleteReportDefinitionErrorBody,
    delete_report_definition_error_mapper,
)
from ..errors.describe_report_definitions_error import (
    DescribeReportDefinitionsErrorBody,
    describe_report_definitions_error_mapper,
)
from ..errors.modify_report_definition_error import (
    ModifyReportDefinitionErrorBody,
    modify_report_definition_error_mapper,
)
from ..errors.put_report_definition_error import PutReportDefinitionErrorBody, put_report_definition_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_report_definition_api import (
    XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr,
)
from ..models.enums.x_amz_target_describe_report_definitions import XAmzTargetDescribeReportDefinitionsOrStr
from ..models.enums.x_amz_target_modify_report_definition import XAmzTargetModifyReportDefinitionOrStr
from ..models.enums.x_amz_target_put_report_definition import XAmzTargetPutReportDefinitionOrStr
from ..server.server import Server


class ReportDefinitionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReportDefinitionApiWithRawResponse(client, server, auth)

    def delete_report_definition(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified report. Any tags associated with the report are also deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_report_definition(x_amz_target, request_options=request_options))

    def describe_report_definitions(
        self,
        x_amz_target: XAmzTargetDescribeReportDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the Amazon Web Services Cost and Usage Report available to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_report_definitions(x_amz_target, request_options=request_options)
        )

    def modify_report_definition(
        self,
        x_amz_target: XAmzTargetModifyReportDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allows you to programmatically update your report preferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_report_definition(x_amz_target, request_options=request_options))

    def put_report_definition(
        self, x_amz_target: XAmzTargetPutReportDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new report using the description that you provide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateReportNameException; ReportLimitReachedException; ResourceNotFoundException;
                ValidationException InternalErrorException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_report_definition(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ReportDefinitionApiWithRawResponse:
        return self._with_raw_response


class AsyncReportDefinitionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReportDefinitionApiWithRawResponse(client, server, auth)

    async def delete_report_definition(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified report. Any tags associated with the report are also deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_report_definition(x_amz_target, request_options=request_options)
        )

    async def describe_report_definitions(
        self,
        x_amz_target: XAmzTargetDescribeReportDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the Amazon Web Services Cost and Usage Report available to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_report_definitions(x_amz_target, request_options=request_options)
        )

    async def modify_report_definition(
        self,
        x_amz_target: XAmzTargetModifyReportDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allows you to programmatically update your report preferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_report_definition(x_amz_target, request_options=request_options)
        )

    async def put_report_definition(
        self,
        x_amz_target: XAmzTargetPutReportDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new report using the description that you provide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateReportNameException; ReportLimitReachedException; ResourceNotFoundException;
                ValidationException InternalErrorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_report_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReportDefinitionApiWithRawResponse:
        return self._with_raw_response


class ReportDefinitionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_report_definition(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReportDefinitionErrorBody]:
        """Deletes the specified report. Any tags associated with the report are also deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api(
                "/#DeleteReportDefinition"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_report_definition_error_mapper,
            request_options=request_options,
        )

    def describe_report_definitions(
        self,
        x_amz_target: XAmzTargetDescribeReportDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReportDefinitionsErrorBody]:
        """Lists the Amazon Web Services Cost and Usage Report available to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api(
                "/#DescribeReportDefinitions"
            ),
            headers=[
                param[XAmzTargetDescribeReportDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_report_definitions_error_mapper,
            request_options=request_options,
        )

    def modify_report_definition(
        self,
        x_amz_target: XAmzTargetModifyReportDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReportDefinitionErrorBody]:
        """Allows you to programmatically update your report preferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api(
                "/#ModifyReportDefinition"
            ),
            headers=[
                param[XAmzTargetModifyReportDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_report_definition_error_mapper,
            request_options=request_options,
        )

    def put_report_definition(
        self, x_amz_target: XAmzTargetPutReportDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutReportDefinitionErrorBody]:
        """Creates a new report using the description that you provide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api("/#PutReportDefinition"),
            headers=[
                param[XAmzTargetPutReportDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_report_definition_error_mapper,
            request_options=request_options,
        )


class AsyncReportDefinitionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_report_definition(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteReportDefinitionErrorBody]:
        """Deletes the specified report. Any tags associated with the report are also deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api(
                "/#DeleteReportDefinition"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_report_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_report_definitions(
        self,
        x_amz_target: XAmzTargetDescribeReportDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReportDefinitionsErrorBody]:
        """Lists the Amazon Web Services Cost and Usage Report available to this account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api(
                "/#DescribeReportDefinitions"
            ),
            headers=[
                param[XAmzTargetDescribeReportDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_report_definitions_error_mapper,
            request_options=request_options,
        )

    async def modify_report_definition(
        self,
        x_amz_target: XAmzTargetModifyReportDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyReportDefinitionErrorBody]:
        """Allows you to programmatically update your report preferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api(
                "/#ModifyReportDefinition"
            ),
            headers=[
                param[XAmzTargetModifyReportDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_report_definition_error_mapper,
            request_options=request_options,
        )

    async def put_report_definition(
        self,
        x_amz_target: XAmzTargetPutReportDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutReportDefinitionErrorBody]:
        """Creates a new report using the description that you provide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_report_definition_api("/#PutReportDefinition"),
            headers=[
                param[XAmzTargetPutReportDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_report_definition_error_mapper,
            request_options=request_options,
        )
