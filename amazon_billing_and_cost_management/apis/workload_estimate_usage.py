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
from ..errors.batch_create_workload_estimate_usage_error import (
    BatchCreateWorkloadEstimateUsageErrorBody,
    batch_create_workload_estimate_usage_error_mapper,
)
from ..errors.batch_delete_workload_estimate_usage_error import (
    BatchDeleteWorkloadEstimateUsageErrorBody,
    batch_delete_workload_estimate_usage_error_mapper,
)
from ..errors.batch_update_workload_estimate_usage_error import (
    BatchUpdateWorkloadEstimateUsageErrorBody,
    batch_update_workload_estimate_usage_error_mapper,
)
from ..errors.list_workload_estimate_usage_error import (
    ListWorkloadEstimateUsageErrorBody,
    list_workload_estimate_usage_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_workload_estimate_usage_api import (
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
)
from ..models.enums.x_amz_target_batch_delete_workload_estimate_usage import (
    XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr,
)
from ..models.enums.x_amz_target_batch_update_workload_estimate_usage import (
    XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr,
)
from ..models.enums.x_amz_target_list_workload_estimate_usage import XAmzTargetListWorkloadEstimateUsageOrStr
from ..server.server import Server


class WorkloadEstimateUsage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkloadEstimateUsageWithRawResponse(client, server, auth)

    def batch_create_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create Amazon Web Services service usage that you want to model in a Workload Estimate. The
        BatchCreateWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for
        Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateWorkloadEstimateUsage in
        your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                ServiceQuotaExceededException AccessDeniedException InternalServerException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_create_workload_estimate_usage(x_amz_target, request_options=request_options)
        )

    def batch_delete_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete usage that you have created in a Workload estimate. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateWorkloadEstimateUsage. The BatchDeleteWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException
                ServiceQuotaExceededException AccessDeniedException InternalServerException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_workload_estimate_usage(x_amz_target, request_options=request_options)
        )

    def batch_update_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Update a newly added or existing usage lines. You can update the usage amounts and usage group based on a
        usage ID and a Workload estimate ID. The BatchUpdateWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException
                ServiceQuotaExceededException AccessDeniedException InternalServerException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_workload_estimate_usage(x_amz_target, request_options=request_options)
        )

    def list_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetListWorkloadEstimateUsageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the usage associated with a workload estimate.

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
            self._with_raw_response.list_workload_estimate_usage(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> WorkloadEstimateUsageWithRawResponse:
        return self._with_raw_response


class AsyncWorkloadEstimateUsage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkloadEstimateUsageWithRawResponse(client, server, auth)

    async def batch_create_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create Amazon Web Services service usage that you want to model in a Workload Estimate. The
        BatchCreateWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for
        Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateWorkloadEstimateUsage in
        your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                ServiceQuotaExceededException AccessDeniedException InternalServerException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_create_workload_estimate_usage(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_delete_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete usage that you have created in a Workload estimate. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateWorkloadEstimateUsage. The BatchDeleteWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException
                ServiceQuotaExceededException AccessDeniedException InternalServerException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_workload_estimate_usage(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_update_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Update a newly added or existing usage lines. You can update the usage amounts and usage group based on a
        usage ID and a Workload estimate ID. The BatchUpdateWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException
                ServiceQuotaExceededException AccessDeniedException InternalServerException ThrottlingException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_workload_estimate_usage(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetListWorkloadEstimateUsageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the usage associated with a workload estimate.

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
            await self._with_raw_response.list_workload_estimate_usage(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncWorkloadEstimateUsageWithRawResponse:
        return self._with_raw_response


class WorkloadEstimateUsageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateWorkloadEstimateUsageErrorBody]:
        """Create Amazon Web Services service usage that you want to model in a Workload Estimate. The
        BatchCreateWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for
        Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateWorkloadEstimateUsage in
        your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchCreateWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_create_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )

    def batch_delete_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteWorkloadEstimateUsageErrorBody]:
        """Delete usage that you have created in a Workload estimate. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateWorkloadEstimateUsage. The BatchDeleteWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchDeleteWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )

    def batch_update_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateWorkloadEstimateUsageErrorBody]:
        """Update a newly added or existing usage lines. You can update the usage amounts and usage group based on a
        usage ID and a Workload estimate ID. The BatchUpdateWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchUpdateWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_update_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )

    def list_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetListWorkloadEstimateUsageOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListWorkloadEstimateUsageErrorBody]:
        """Lists the usage associated with a workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetListWorkloadEstimateUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )


class AsyncWorkloadEstimateUsageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateWorkloadEstimateUsageErrorBody]:
        """Create Amazon Web Services service usage that you want to model in a Workload Estimate. The
        BatchCreateWorkloadEstimateUsage operation doesn't have its own IAM permission. To authorize this operation for
        Amazon Web Services principals, include the permission bcm-pricing-calculator:CreateWorkloadEstimateUsage in
        your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchCreateWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_create_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteWorkloadEstimateUsageErrorBody]:
        """Delete usage that you have created in a Workload estimate. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateWorkloadEstimateUsage. The BatchDeleteWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchDeleteWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )

    async def batch_update_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateWorkloadEstimateUsageErrorBody]:
        """Update a newly added or existing usage lines. You can update the usage amounts and usage group based on a
        usage ID and a Workload estimate ID. The BatchUpdateWorkloadEstimateUsage operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateWorkloadEstimateUsage in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchUpdateWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_update_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )

    async def list_workload_estimate_usage(
        self,
        x_amz_target: XAmzTargetListWorkloadEstimateUsageOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListWorkloadEstimateUsageErrorBody]:
        """Lists the usage associated with a workload estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListWorkloadEstimateUsage"
            ),
            headers=[
                param[XAmzTargetListWorkloadEstimateUsageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_workload_estimate_usage_error_mapper,
            request_options=request_options,
        )
