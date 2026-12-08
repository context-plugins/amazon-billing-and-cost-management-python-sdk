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
from ..errors.create_workload_estimate_error import (
    CreateWorkloadEstimateErrorBody,
    create_workload_estimate_error_mapper,
)
from ..errors.delete_workload_estimate_error import (
    DeleteWorkloadEstimateErrorBody,
    delete_workload_estimate_error_mapper,
)
from ..errors.get_workload_estimate_error import GetWorkloadEstimateErrorBody, get_workload_estimate_error_mapper
from ..errors.list_workload_estimates_error import ListWorkloadEstimatesErrorBody, list_workload_estimates_error_mapper
from ..errors.update_workload_estimate_error import (
    UpdateWorkloadEstimateErrorBody,
    update_workload_estimate_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_workload_estimate_api import (
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr,
)
from ..models.enums.x_amz_target_delete_workload_estimate import XAmzTargetDeleteWorkloadEstimateOrStr
from ..models.enums.x_amz_target_get_workload_estimate import XAmzTargetGetWorkloadEstimateOrStr
from ..models.enums.x_amz_target_list_workload_estimates import XAmzTargetListWorkloadEstimatesOrStr
from ..models.enums.x_amz_target_update_workload_estimate import XAmzTargetUpdateWorkloadEstimateOrStr
from ..server.server import Server


class WorkloadEstimate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkloadEstimateWithRawResponse(client, server, auth)

    def create_workload_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new workload estimate to model costs for a specific workload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ServiceQuotaExceededException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_workload_estimate(x_amz_target, request_options=request_options))

    def delete_workload_estimate(
        self,
        x_amz_target: XAmzTargetDeleteWorkloadEstimateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_workload_estimate(x_amz_target, request_options=request_options))

    def get_workload_estimate(
        self, x_amz_target: XAmzTargetGetWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of a specific workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_workload_estimate(x_amz_target, request_options=request_options))

    def list_workload_estimates(
        self, x_amz_target: XAmzTargetListWorkloadEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all workload estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_workload_estimates(x_amz_target, request_options=request_options))

    def update_workload_estimate(
        self,
        x_amz_target: XAmzTargetUpdateWorkloadEstimateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_workload_estimate(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> WorkloadEstimateWithRawResponse:
        return self._with_raw_response


class AsyncWorkloadEstimate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkloadEstimateWithRawResponse(client, server, auth)

    async def create_workload_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new workload estimate to model costs for a specific workload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ServiceQuotaExceededException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_workload_estimate(x_amz_target, request_options=request_options)
        )

    async def delete_workload_estimate(
        self,
        x_amz_target: XAmzTargetDeleteWorkloadEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workload_estimate(x_amz_target, request_options=request_options)
        )

    async def get_workload_estimate(
        self,
        x_amz_target: XAmzTargetGetWorkloadEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details of a specific workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_workload_estimate(x_amz_target, request_options=request_options)
        )

    async def list_workload_estimates(
        self,
        x_amz_target: XAmzTargetListWorkloadEstimatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all workload estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_workload_estimates(x_amz_target, request_options=request_options)
        )

    async def update_workload_estimate(
        self,
        x_amz_target: XAmzTargetUpdateWorkloadEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_workload_estimate(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncWorkloadEstimateWithRawResponse:
        return self._with_raw_response


class WorkloadEstimateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workload_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateWorkloadEstimateErrorBody]:
        """Creates a new workload estimate to model costs for a specific workload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#CreateWorkloadEstimate"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_workload_estimate_error_mapper,
            request_options=request_options,
        )

    def delete_workload_estimate(
        self,
        x_amz_target: XAmzTargetDeleteWorkloadEstimateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteWorkloadEstimateErrorBody]:
        """Deletes an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#DeleteWorkloadEstimate"),
            headers=[
                param[XAmzTargetDeleteWorkloadEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_workload_estimate_error_mapper,
            request_options=request_options,
        )

    def get_workload_estimate(
        self, x_amz_target: XAmzTargetGetWorkloadEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetWorkloadEstimateErrorBody]:
        """Retrieves details of a specific workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#GetWorkloadEstimate"),
            headers=[
                param[XAmzTargetGetWorkloadEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_workload_estimate_error_mapper,
            request_options=request_options,
        )

    def list_workload_estimates(
        self, x_amz_target: XAmzTargetListWorkloadEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWorkloadEstimatesErrorBody]:
        """Lists all workload estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#ListWorkloadEstimates"),
            headers=[
                param[XAmzTargetListWorkloadEstimatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_workload_estimates_error_mapper,
            request_options=request_options,
        )

    def update_workload_estimate(
        self,
        x_amz_target: XAmzTargetUpdateWorkloadEstimateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateWorkloadEstimateErrorBody]:
        """Updates an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#UpdateWorkloadEstimate"),
            headers=[
                param[XAmzTargetUpdateWorkloadEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_workload_estimate_error_mapper,
            request_options=request_options,
        )


class AsyncWorkloadEstimateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workload_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateWorkloadEstimateErrorBody]:
        """Creates a new workload estimate to model costs for a specific workload.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#CreateWorkloadEstimate"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_workload_estimate_error_mapper,
            request_options=request_options,
        )

    async def delete_workload_estimate(
        self,
        x_amz_target: XAmzTargetDeleteWorkloadEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteWorkloadEstimateErrorBody]:
        """Deletes an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#DeleteWorkloadEstimate"),
            headers=[
                param[XAmzTargetDeleteWorkloadEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_workload_estimate_error_mapper,
            request_options=request_options,
        )

    async def get_workload_estimate(
        self,
        x_amz_target: XAmzTargetGetWorkloadEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetWorkloadEstimateErrorBody]:
        """Retrieves details of a specific workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#GetWorkloadEstimate"),
            headers=[
                param[XAmzTargetGetWorkloadEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_workload_estimate_error_mapper,
            request_options=request_options,
        )

    async def list_workload_estimates(
        self,
        x_amz_target: XAmzTargetListWorkloadEstimatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListWorkloadEstimatesErrorBody]:
        """Lists all workload estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#ListWorkloadEstimates"),
            headers=[
                param[XAmzTargetListWorkloadEstimatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_workload_estimates_error_mapper,
            request_options=request_options,
        )

    async def update_workload_estimate(
        self,
        x_amz_target: XAmzTargetUpdateWorkloadEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateWorkloadEstimateErrorBody]:
        """Updates an existing workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#UpdateWorkloadEstimate"),
            headers=[
                param[XAmzTargetUpdateWorkloadEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_workload_estimate_error_mapper,
            request_options=request_options,
        )
