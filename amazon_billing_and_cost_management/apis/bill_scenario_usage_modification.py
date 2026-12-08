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
from ..errors.batch_create_bill_scenario_usage_modification_error import (
    BatchCreateBillScenarioUsageModificationErrorBody,
    batch_create_bill_scenario_usage_modification_error_mapper,
)
from ..errors.batch_delete_bill_scenario_usage_modification_error import (
    BatchDeleteBillScenarioUsageModificationErrorBody,
    batch_delete_bill_scenario_usage_modification_error_mapper,
)
from ..errors.batch_update_bill_scenario_usage_modification_error import (
    BatchUpdateBillScenarioUsageModificationErrorBody,
    batch_update_bill_scenario_usage_modification_error_mapper,
)
from ..errors.list_bill_scenario_usage_modifications_error import (
    ListBillScenarioUsageModificationsErrorBody,
    list_bill_scenario_usage_modifications_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_bill_scenario_usage_modification_api import (
    XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
)
from ..models.enums.x_amz_target_batch_delete_bill_scenario_usage_modification import (
    XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr,
)
from ..models.enums.x_amz_target_batch_update_bill_scenario_usage_modification import (
    XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr,
)
from ..models.enums.x_amz_target_list_bill_scenario_usage_modifications import (
    XAmzTargetListBillScenarioUsageModificationsOrStr,
)
from ..server.server import Server


class BillScenarioUsageModification:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BillScenarioUsageModificationWithRawResponse(client, server, auth)

    def batch_create_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create Amazon Web Services service usage that you want to model in a Bill Scenario. The
        BatchCreateBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this
        operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioUsageModification in your policies.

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
            self._with_raw_response.batch_create_bill_scenario_usage_modification(
                x_amz_target, request_options=request_options
            ),
        )

    def batch_delete_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete usage that you have created in a Bill Scenario. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateBillScenarioUsageModification. The BatchDeleteBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteBillScenarioUsageModification in your policies.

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
            self._with_raw_response.batch_delete_bill_scenario_usage_modification(
                x_amz_target, request_options=request_options
            ),
        )

    def batch_update_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Update a newly added or existing usage lines. You can update the usage amounts, usage hour, and usage group
        based on a usage ID and a Bill scenario ID. The BatchUpdateBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioUsageModification in your policies.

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
            self._with_raw_response.batch_update_bill_scenario_usage_modification(
                x_amz_target, request_options=request_options
            ),
        )

    def list_bill_scenario_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioUsageModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the usage modifications associated with a bill scenario.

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
            self._with_raw_response.list_bill_scenario_usage_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BillScenarioUsageModificationWithRawResponse:
        return self._with_raw_response


class AsyncBillScenarioUsageModification:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBillScenarioUsageModificationWithRawResponse(client, server, auth)

    async def batch_create_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create Amazon Web Services service usage that you want to model in a Bill Scenario. The
        BatchCreateBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this
        operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioUsageModification in your policies.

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
            await self._with_raw_response.batch_create_bill_scenario_usage_modification(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_delete_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete usage that you have created in a Bill Scenario. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateBillScenarioUsageModification. The BatchDeleteBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteBillScenarioUsageModification in your policies.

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
            await self._with_raw_response.batch_delete_bill_scenario_usage_modification(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_update_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Update a newly added or existing usage lines. You can update the usage amounts, usage hour, and usage group
        based on a usage ID and a Bill scenario ID. The BatchUpdateBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioUsageModification in your policies.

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
            await self._with_raw_response.batch_update_bill_scenario_usage_modification(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_bill_scenario_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioUsageModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the usage modifications associated with a bill scenario.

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
            await self._with_raw_response.list_bill_scenario_usage_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBillScenarioUsageModificationWithRawResponse:
        return self._with_raw_response


class BillScenarioUsageModificationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateBillScenarioUsageModificationErrorBody]:
        """Create Amazon Web Services service usage that you want to model in a Bill Scenario. The
        BatchCreateBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this
        operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioUsageModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchCreateBillScenarioUsageModification"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_create_bill_scenario_usage_modification_error_mapper,
            request_options=request_options,
        )

    def batch_delete_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteBillScenarioUsageModificationErrorBody]:
        """Delete usage that you have created in a Bill Scenario. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateBillScenarioUsageModification. The BatchDeleteBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteBillScenarioUsageModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchDeleteBillScenarioUsageModification"
            ),
            headers=[
                param[XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_bill_scenario_usage_modification_error_mapper,
            request_options=request_options,
        )

    def batch_update_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateBillScenarioUsageModificationErrorBody]:
        """Update a newly added or existing usage lines. You can update the usage amounts, usage hour, and usage group
        based on a usage ID and a Bill scenario ID. The BatchUpdateBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioUsageModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchUpdateBillScenarioUsageModification"
            ),
            headers=[
                param[XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_update_bill_scenario_usage_modification_error_mapper,
            request_options=request_options,
        )

    def list_bill_scenario_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioUsageModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillScenarioUsageModificationsErrorBody]:
        """Lists the usage modifications associated with a bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillScenarioUsageModifications"
            ),
            headers=[
                param[XAmzTargetListBillScenarioUsageModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_scenario_usage_modifications_error_mapper,
            request_options=request_options,
        )


class AsyncBillScenarioUsageModificationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateBillScenarioUsageModificationErrorBody]:
        """Create Amazon Web Services service usage that you want to model in a Bill Scenario. The
        BatchCreateBillScenarioUsageModification operation doesn't have its own IAM permission. To authorize this
        operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioUsageModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchCreateBillScenarioUsageModification"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_create_bill_scenario_usage_modification_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteBillScenarioUsageModificationErrorBody]:
        """Delete usage that you have created in a Bill Scenario. You can only delete usage that you had added and
        cannot model deletion (or removal) of a existing usage. If you want model removal of an existing usage, see
        BatchUpdateBillScenarioUsageModification. The BatchDeleteBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:DeleteBillScenarioUsageModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchDeleteBillScenarioUsageModification"
            ),
            headers=[
                param[XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_bill_scenario_usage_modification_error_mapper,
            request_options=request_options,
        )

    async def batch_update_bill_scenario_usage_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateBillScenarioUsageModificationErrorBody]:
        """Update a newly added or existing usage lines. You can update the usage amounts, usage hour, and usage group
        based on a usage ID and a Bill scenario ID. The BatchUpdateBillScenarioUsageModification operation doesn't have
        its own IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioUsageModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchUpdateBillScenarioUsageModification"
            ),
            headers=[
                param[XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_update_bill_scenario_usage_modification_error_mapper,
            request_options=request_options,
        )

    async def list_bill_scenario_usage_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioUsageModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillScenarioUsageModificationsErrorBody]:
        """Lists the usage modifications associated with a bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillScenarioUsageModifications"
            ),
            headers=[
                param[XAmzTargetListBillScenarioUsageModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_scenario_usage_modifications_error_mapper,
            request_options=request_options,
        )
