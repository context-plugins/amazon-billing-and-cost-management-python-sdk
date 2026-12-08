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
from ..errors.create_scheduled_report_error import CreateScheduledReportErrorBody, create_scheduled_report_error_mapper
from ..errors.delete_scheduled_report_error import DeleteScheduledReportErrorBody, delete_scheduled_report_error_mapper
from ..errors.execute_scheduled_report_error import (
    ExecuteScheduledReportErrorBody,
    execute_scheduled_report_error_mapper,
)
from ..errors.get_scheduled_report_error import GetScheduledReportErrorBody, get_scheduled_report_error_mapper
from ..errors.list_scheduled_reports_error import ListScheduledReportsErrorBody, list_scheduled_reports_error_mapper
from ..errors.update_scheduled_report_error import UpdateScheduledReportErrorBody, update_scheduled_report_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_scheduled_report_api import (
    XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr,
)
from ..models.enums.x_amz_target_delete_scheduled_report import XAmzTargetDeleteScheduledReportOrStr
from ..models.enums.x_amz_target_execute_scheduled_report import XAmzTargetExecuteScheduledReportOrStr
from ..models.enums.x_amz_target_get_scheduled_report import XAmzTargetGetScheduledReportOrStr
from ..models.enums.x_amz_target_list_scheduled_reports import XAmzTargetListScheduledReportsOrStr
from ..models.enums.x_amz_target_update_scheduled_report import XAmzTargetUpdateScheduledReportOrStr
from ..server.server import Server


class ScheduledReportApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScheduledReportApiWithRawResponse(client, server, auth)

    def create_scheduled_report(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers
        dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_scheduled_report(x_amz_target, request_options=request_options))

    def delete_scheduled_report(
        self, x_amz_target: XAmzTargetDeleteScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified scheduled report. This is an irreversible operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_scheduled_report(x_amz_target, request_options=request_options))

    def execute_scheduled_report(
        self,
        x_amz_target: XAmzTargetExecuteScheduledReportOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report
        must be in ENABLED state. Calling this operation on a DISABLED scheduled report returns a ValidationException.
        If a clientToken is provided, the service uses it for idempotency. Requests with the same client token will not
        trigger a new execution within the same minute.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_scheduled_report(x_amz_target, request_options=request_options))

    def get_scheduled_report(
        self, x_amz_target: XAmzTargetGetScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the configuration and metadata of a specified scheduled report.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_scheduled_report(x_amz_target, request_options=request_options))

    def list_scheduled_reports(
        self, x_amz_target: XAmzTargetListScheduledReportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of scheduled reports in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_scheduled_reports(x_amz_target, request_options=request_options))

    def update_scheduled_report(
        self, x_amz_target: XAmzTargetUpdateScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing scheduled report's properties, including its name, description, schedule configuration,
        and widget settings. Only the parameters included in the request are updated; all other properties remain
        unchanged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_scheduled_report(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ScheduledReportApiWithRawResponse:
        return self._with_raw_response


class AsyncScheduledReportApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScheduledReportApiWithRawResponse(client, server, auth)

    async def create_scheduled_report(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers
        dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_scheduled_report(x_amz_target, request_options=request_options)
        )

    async def delete_scheduled_report(
        self,
        x_amz_target: XAmzTargetDeleteScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified scheduled report. This is an irreversible operation.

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
            await self._with_raw_response.delete_scheduled_report(x_amz_target, request_options=request_options)
        )

    async def execute_scheduled_report(
        self,
        x_amz_target: XAmzTargetExecuteScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report
        must be in ENABLED state. Calling this operation on a DISABLED scheduled report returns a ValidationException.
        If a clientToken is provided, the service uses it for idempotency. Requests with the same client token will not
        trigger a new execution within the same minute.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.execute_scheduled_report(x_amz_target, request_options=request_options)
        )

    async def get_scheduled_report(
        self,
        x_amz_target: XAmzTargetGetScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration and metadata of a specified scheduled report.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_scheduled_report(x_amz_target, request_options=request_options))

    async def list_scheduled_reports(
        self,
        x_amz_target: XAmzTargetListScheduledReportsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of scheduled reports in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_scheduled_reports(x_amz_target, request_options=request_options)
        )

    async def update_scheduled_report(
        self,
        x_amz_target: XAmzTargetUpdateScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing scheduled report's properties, including its name, description, schedule configuration,
        and widget settings. Only the parameters included in the request are updated; all other properties remain
        unchanged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_scheduled_report(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncScheduledReportApiWithRawResponse:
        return self._with_raw_response


class ScheduledReportApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_scheduled_report(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateScheduledReportErrorBody]:
        """Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers
        dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#CreateScheduledReport"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_scheduled_report_error_mapper,
            request_options=request_options,
        )

    def delete_scheduled_report(
        self, x_amz_target: XAmzTargetDeleteScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteScheduledReportErrorBody]:
        """Deletes a specified scheduled report. This is an irreversible operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#DeleteScheduledReport"),
            headers=[
                param[XAmzTargetDeleteScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_scheduled_report_error_mapper,
            request_options=request_options,
        )

    def execute_scheduled_report(
        self,
        x_amz_target: XAmzTargetExecuteScheduledReportOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteScheduledReportErrorBody]:
        """Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report
        must be in ENABLED state. Calling this operation on a DISABLED scheduled report returns a ValidationException.
        If a clientToken is provided, the service uses it for idempotency. Requests with the same client token will not
        trigger a new execution within the same minute.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#ExecuteScheduledReport"),
            headers=[
                param[XAmzTargetExecuteScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_scheduled_report_error_mapper,
            request_options=request_options,
        )

    def get_scheduled_report(
        self, x_amz_target: XAmzTargetGetScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetScheduledReportErrorBody]:
        """Retrieves the configuration and metadata of a specified scheduled report.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#GetScheduledReport"),
            headers=[
                param[XAmzTargetGetScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_scheduled_report_error_mapper,
            request_options=request_options,
        )

    def list_scheduled_reports(
        self, x_amz_target: XAmzTargetListScheduledReportsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListScheduledReportsErrorBody]:
        """Returns a list of scheduled reports in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#ListScheduledReports"),
            headers=[
                param[XAmzTargetListScheduledReportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_scheduled_reports_error_mapper,
            request_options=request_options,
        )

    def update_scheduled_report(
        self, x_amz_target: XAmzTargetUpdateScheduledReportOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateScheduledReportErrorBody]:
        """Updates an existing scheduled report's properties, including its name, description, schedule configuration,
        and widget settings. Only the parameters included in the request are updated; all other properties remain
        unchanged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#UpdateScheduledReport"),
            headers=[
                param[XAmzTargetUpdateScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_scheduled_report_error_mapper,
            request_options=request_options,
        )


class AsyncScheduledReportApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_scheduled_report(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateScheduledReportErrorBody]:
        """Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers
        dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery
        time.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#CreateScheduledReport"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceScheduledReportApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_scheduled_report_error_mapper,
            request_options=request_options,
        )

    async def delete_scheduled_report(
        self,
        x_amz_target: XAmzTargetDeleteScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteScheduledReportErrorBody]:
        """Deletes a specified scheduled report. This is an irreversible operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#DeleteScheduledReport"),
            headers=[
                param[XAmzTargetDeleteScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_scheduled_report_error_mapper,
            request_options=request_options,
        )

    async def execute_scheduled_report(
        self,
        x_amz_target: XAmzTargetExecuteScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteScheduledReportErrorBody]:
        """Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report
        must be in ENABLED state. Calling this operation on a DISABLED scheduled report returns a ValidationException.
        If a clientToken is provided, the service uses it for idempotency. Requests with the same client token will not
        trigger a new execution within the same minute.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#ExecuteScheduledReport"),
            headers=[
                param[XAmzTargetExecuteScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_scheduled_report_error_mapper,
            request_options=request_options,
        )

    async def get_scheduled_report(
        self,
        x_amz_target: XAmzTargetGetScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetScheduledReportErrorBody]:
        """Retrieves the configuration and metadata of a specified scheduled report.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#GetScheduledReport"),
            headers=[
                param[XAmzTargetGetScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_scheduled_report_error_mapper,
            request_options=request_options,
        )

    async def list_scheduled_reports(
        self,
        x_amz_target: XAmzTargetListScheduledReportsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListScheduledReportsErrorBody]:
        """Returns a list of scheduled reports in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#ListScheduledReports"),
            headers=[
                param[XAmzTargetListScheduledReportsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_scheduled_reports_error_mapper,
            request_options=request_options,
        )

    async def update_scheduled_report(
        self,
        x_amz_target: XAmzTargetUpdateScheduledReportOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateScheduledReportErrorBody]:
        """Updates an existing scheduled report's properties, including its name, description, schedule configuration,
        and widget settings. Only the parameters included in the request are updated; all other properties remain
        unchanged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_dashboard_api("/#UpdateScheduledReport"),
            headers=[
                param[XAmzTargetUpdateScheduledReportOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_scheduled_report_error_mapper,
            request_options=request_options,
        )
