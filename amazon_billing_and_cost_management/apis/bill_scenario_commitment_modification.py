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
from ..errors.batch_create_bill_scenario_commitment_modification_error import (
    BatchCreateBillScenarioCommitmentModificationErrorBody,
    batch_create_bill_scenario_commitment_modification_error_mapper,
)
from ..errors.batch_delete_bill_scenario_commitment_modification_error import (
    BatchDeleteBillScenarioCommitmentModificationErrorBody,
    batch_delete_bill_scenario_commitment_modification_error_mapper,
)
from ..errors.batch_update_bill_scenario_commitment_modification_error import (
    BatchUpdateBillScenarioCommitmentModificationErrorBody,
    batch_update_bill_scenario_commitment_modification_error_mapper,
)
from ..errors.list_bill_scenario_commitment_modifications_error import (
    ListBillScenarioCommitmentModificationsErrorBody,
    list_bill_scenario_commitment_modifications_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_bill_scenario_commitment_modification_api import (
    XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr,
)
from ..models.enums.x_amz_target_batch_delete_bill_scenario_commitment_modification import (
    XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr,
)
from ..models.enums.x_amz_target_batch_update_bill_scenario_commitment_modification import (
    XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr,
)
from ..models.enums.x_amz_target_list_bill_scenario_commitment_modifications import (
    XAmzTargetListBillScenarioCommitmentModificationsOrStr,
)
from ..server.server import Server


class BillScenarioCommitmentModification:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BillScenarioCommitmentModificationWithRawResponse(client, server, auth)

    def batch_create_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create Compute Savings Plans, EC2 Instance Savings Plans, or EC2 Reserved Instances commitments that you want
        to model in a Bill Scenario. The BatchCreateBillScenarioCommitmentModification operation doesn't have its own
        IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioCommitmentModification in your policies.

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
            self._with_raw_response.batch_create_bill_scenario_commitment_modification(
                x_amz_target, request_options=request_options
            ),
        )

    def batch_delete_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete commitment that you have created in a Bill Scenario. You can only delete a commitment that you had
        added and cannot model deletion (or removal) of a existing commitment. If you want model deletion of an existing
        commitment, see the negate BillScenarioCommitmentModificationAction of
        BatchCreateBillScenarioCommitmentModification operation. The BatchDeleteBillScenarioCommitmentModification
        operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals,
        include the permission bcm-pricing-calculator:DeleteBillScenarioCommitmentModification in your policies.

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
            self._with_raw_response.batch_delete_bill_scenario_commitment_modification(
                x_amz_target, request_options=request_options
            ),
        )

    def batch_update_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Update a newly added or existing commitment. You can update the commitment group based on a commitment ID and
        a Bill scenario ID. The BatchUpdateBillScenarioCommitmentModification operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioCommitmentModification in your policies.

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
            self._with_raw_response.batch_update_bill_scenario_commitment_modification(
                x_amz_target, request_options=request_options
            ),
        )

    def list_bill_scenario_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioCommitmentModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the commitment modifications associated with a bill scenario.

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
            self._with_raw_response.list_bill_scenario_commitment_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> BillScenarioCommitmentModificationWithRawResponse:
        return self._with_raw_response


class AsyncBillScenarioCommitmentModification:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBillScenarioCommitmentModificationWithRawResponse(client, server, auth)

    async def batch_create_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create Compute Savings Plans, EC2 Instance Savings Plans, or EC2 Reserved Instances commitments that you want
        to model in a Bill Scenario. The BatchCreateBillScenarioCommitmentModification operation doesn't have its own
        IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioCommitmentModification in your policies.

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
            await self._with_raw_response.batch_create_bill_scenario_commitment_modification(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_delete_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete commitment that you have created in a Bill Scenario. You can only delete a commitment that you had
        added and cannot model deletion (or removal) of a existing commitment. If you want model deletion of an existing
        commitment, see the negate BillScenarioCommitmentModificationAction of
        BatchCreateBillScenarioCommitmentModification operation. The BatchDeleteBillScenarioCommitmentModification
        operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals,
        include the permission bcm-pricing-calculator:DeleteBillScenarioCommitmentModification in your policies.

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
            await self._with_raw_response.batch_delete_bill_scenario_commitment_modification(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_update_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Update a newly added or existing commitment. You can update the commitment group based on a commitment ID and
        a Bill scenario ID. The BatchUpdateBillScenarioCommitmentModification operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioCommitmentModification in your policies.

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
            await self._with_raw_response.batch_update_bill_scenario_commitment_modification(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_bill_scenario_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioCommitmentModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the commitment modifications associated with a bill scenario.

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
            await self._with_raw_response.list_bill_scenario_commitment_modifications(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBillScenarioCommitmentModificationWithRawResponse:
        return self._with_raw_response


class BillScenarioCommitmentModificationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateBillScenarioCommitmentModificationErrorBody]:
        """Create Compute Savings Plans, EC2 Instance Savings Plans, or EC2 Reserved Instances commitments that you want
        to model in a Bill Scenario. The BatchCreateBillScenarioCommitmentModification operation doesn't have its own
        IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioCommitmentModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchCreateBillScenarioCommitmentModification"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_create_bill_scenario_commitment_modification_error_mapper,
            request_options=request_options,
        )

    def batch_delete_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteBillScenarioCommitmentModificationErrorBody]:
        """Delete commitment that you have created in a Bill Scenario. You can only delete a commitment that you had
        added and cannot model deletion (or removal) of a existing commitment. If you want model deletion of an existing
        commitment, see the negate BillScenarioCommitmentModificationAction of
        BatchCreateBillScenarioCommitmentModification operation. The BatchDeleteBillScenarioCommitmentModification
        operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals,
        include the permission bcm-pricing-calculator:DeleteBillScenarioCommitmentModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchDeleteBillScenarioCommitmentModification"
            ),
            headers=[
                param[XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_delete_bill_scenario_commitment_modification_error_mapper,
            request_options=request_options,
        )

    def batch_update_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateBillScenarioCommitmentModificationErrorBody]:
        """Update a newly added or existing commitment. You can update the commitment group based on a commitment ID and
        a Bill scenario ID. The BatchUpdateBillScenarioCommitmentModification operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioCommitmentModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchUpdateBillScenarioCommitmentModification"
            ),
            headers=[
                param[XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_update_bill_scenario_commitment_modification_error_mapper,
            request_options=request_options,
        )

    def list_bill_scenario_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioCommitmentModificationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillScenarioCommitmentModificationsErrorBody]:
        """Lists the commitment modifications associated with a bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillScenarioCommitmentModifications"
            ),
            headers=[
                param[XAmzTargetListBillScenarioCommitmentModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_scenario_commitment_modifications_error_mapper,
            request_options=request_options,
        )


class AsyncBillScenarioCommitmentModificationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def batch_create_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchCreateBillScenarioCommitmentModificationErrorBody]:
        """Create Compute Savings Plans, EC2 Instance Savings Plans, or EC2 Reserved Instances commitments that you want
        to model in a Bill Scenario. The BatchCreateBillScenarioCommitmentModification operation doesn't have its own
        IAM permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:CreateBillScenarioCommitmentModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchCreateBillScenarioCommitmentModification"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_create_bill_scenario_commitment_modification_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDeleteBillScenarioCommitmentModificationErrorBody]:
        """Delete commitment that you have created in a Bill Scenario. You can only delete a commitment that you had
        added and cannot model deletion (or removal) of a existing commitment. If you want model deletion of an existing
        commitment, see the negate BillScenarioCommitmentModificationAction of
        BatchCreateBillScenarioCommitmentModification operation. The BatchDeleteBillScenarioCommitmentModification
        operation doesn't have its own IAM permission. To authorize this operation for Amazon Web Services principals,
        include the permission bcm-pricing-calculator:DeleteBillScenarioCommitmentModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchDeleteBillScenarioCommitmentModification"
            ),
            headers=[
                param[XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_delete_bill_scenario_commitment_modification_error_mapper,
            request_options=request_options,
        )

    async def batch_update_bill_scenario_commitment_modification(
        self,
        x_amz_target: XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchUpdateBillScenarioCommitmentModificationErrorBody]:
        """Update a newly added or existing commitment. You can update the commitment group based on a commitment ID and
        a Bill scenario ID. The BatchUpdateBillScenarioCommitmentModification operation doesn't have its own IAM
        permission. To authorize this operation for Amazon Web Services principals, include the permission
        bcm-pricing-calculator:UpdateBillScenarioCommitmentModification in your policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#BatchUpdateBillScenarioCommitmentModification"
            ),
            headers=[
                param[XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_update_bill_scenario_commitment_modification_error_mapper,
            request_options=request_options,
        )

    async def list_bill_scenario_commitment_modifications(
        self,
        x_amz_target: XAmzTargetListBillScenarioCommitmentModificationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillScenarioCommitmentModificationsErrorBody]:
        """Lists the commitment modifications associated with a bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api(
                "/#ListBillScenarioCommitmentModifications"
            ),
            headers=[
                param[XAmzTargetListBillScenarioCommitmentModificationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_scenario_commitment_modifications_error_mapper,
            request_options=request_options,
        )
