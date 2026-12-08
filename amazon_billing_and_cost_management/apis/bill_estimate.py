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
from ..errors.create_bill_estimate_error import CreateBillEstimateErrorBody, create_bill_estimate_error_mapper
from ..errors.delete_bill_estimate_error import DeleteBillEstimateErrorBody, delete_bill_estimate_error_mapper
from ..errors.get_bill_estimate_error import GetBillEstimateErrorBody, get_bill_estimate_error_mapper
from ..errors.list_bill_estimates_error import ListBillEstimatesErrorBody, list_bill_estimates_error_mapper
from ..errors.update_bill_estimate_error import UpdateBillEstimateErrorBody, update_bill_estimate_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_bill_estimate_api import (
    XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr,
)
from ..models.enums.x_amz_target_delete_bill_estimate import XAmzTargetDeleteBillEstimateOrStr
from ..models.enums.x_amz_target_get_bill_estimate import XAmzTargetGetBillEstimateOrStr
from ..models.enums.x_amz_target_list_bill_estimates import XAmzTargetListBillEstimatesOrStr
from ..models.enums.x_amz_target_update_bill_estimate import XAmzTargetUpdateBillEstimateOrStr
from ..server.server import Server


class BillEstimate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BillEstimateWithRawResponse(client, server, auth)

    def create_bill_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a Bill estimate from a Bill scenario. In the Bill scenario you can model usage addition, usage
        changes, and usage removal. You can also model commitment addition and commitment removal. After all changes in
        a Bill scenario is made satisfactorily, you can call this API with a Bill scenario ID to generate the Bill
        estimate. Bill estimate calculates the pre-tax cost for your consolidated billing family, incorporating all
        modeled usage and commitments alongside existing usage and commitments from your most recent completed
        anniversary bill, with any applicable discounts applied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_bill_estimate(x_amz_target, request_options=request_options))

    def delete_bill_estimate(
        self, x_amz_target: XAmzTargetDeleteBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_bill_estimate(x_amz_target, request_options=request_options))

    def get_bill_estimate(
        self, x_amz_target: XAmzTargetGetBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of a specific bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_bill_estimate(x_amz_target, request_options=request_options))

    def list_bill_estimates(
        self, x_amz_target: XAmzTargetListBillEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all bill estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_bill_estimates(x_amz_target, request_options=request_options))

    def update_bill_estimate(
        self, x_amz_target: XAmzTargetUpdateBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_bill_estimate(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BillEstimateWithRawResponse:
        return self._with_raw_response


class AsyncBillEstimate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBillEstimateWithRawResponse(client, server, auth)

    async def create_bill_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a Bill estimate from a Bill scenario. In the Bill scenario you can model usage addition, usage
        changes, and usage removal. You can also model commitment addition and commitment removal. After all changes in
        a Bill scenario is made satisfactorily, you can call this API with a Bill scenario ID to generate the Bill
        estimate. Bill estimate calculates the pre-tax cost for your consolidated billing family, incorporating all
        modeled usage and commitments alongside existing usage and commitments from your most recent completed
        anniversary bill, with any applicable discounts applied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_bill_estimate(x_amz_target, request_options=request_options))

    async def delete_bill_estimate(
        self,
        x_amz_target: XAmzTargetDeleteBillEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_bill_estimate(x_amz_target, request_options=request_options))

    async def get_bill_estimate(
        self, x_amz_target: XAmzTargetGetBillEstimateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of a specific bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_bill_estimate(x_amz_target, request_options=request_options))

    async def list_bill_estimates(
        self,
        x_amz_target: XAmzTargetListBillEstimatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all bill estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_bill_estimates(x_amz_target, request_options=request_options))

    async def update_bill_estimate(
        self,
        x_amz_target: XAmzTargetUpdateBillEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_bill_estimate(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBillEstimateWithRawResponse:
        return self._with_raw_response


class BillEstimateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_bill_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBillEstimateErrorBody]:
        """Create a Bill estimate from a Bill scenario. In the Bill scenario you can model usage addition, usage
        changes, and usage removal. You can also model commitment addition and commitment removal. After all changes in
        a Bill scenario is made satisfactorily, you can call this API with a Bill scenario ID to generate the Bill
        estimate. Bill estimate calculates the pre-tax cost for your consolidated billing family, incorporating all
        modeled usage and commitments alongside existing usage and commitments from your most recent completed
        anniversary bill, with any applicable discounts applied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#CreateBillEstimate"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_bill_estimate_error_mapper,
            request_options=request_options,
        )

    def delete_bill_estimate(
        self, x_amz_target: XAmzTargetDeleteBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBillEstimateErrorBody]:
        """Deletes an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#DeleteBillEstimate"),
            headers=[
                param[XAmzTargetDeleteBillEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_bill_estimate_error_mapper,
            request_options=request_options,
        )

    def get_bill_estimate(
        self, x_amz_target: XAmzTargetGetBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillEstimateErrorBody]:
        """Retrieves details of a specific bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#GetBillEstimate"),
            headers=[
                param[XAmzTargetGetBillEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_bill_estimate_error_mapper,
            request_options=request_options,
        )

    def list_bill_estimates(
        self, x_amz_target: XAmzTargetListBillEstimatesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBillEstimatesErrorBody]:
        """Lists all bill estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#ListBillEstimates"),
            headers=[
                param[XAmzTargetListBillEstimatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_estimates_error_mapper,
            request_options=request_options,
        )

    def update_bill_estimate(
        self, x_amz_target: XAmzTargetUpdateBillEstimateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBillEstimateErrorBody]:
        """Updates an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#UpdateBillEstimate"),
            headers=[
                param[XAmzTargetUpdateBillEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_bill_estimate_error_mapper,
            request_options=request_options,
        )


class AsyncBillEstimateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_bill_estimate(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBillEstimateErrorBody]:
        """Create a Bill estimate from a Bill scenario. In the Bill scenario you can model usage addition, usage
        changes, and usage removal. You can also model commitment addition and commitment removal. After all changes in
        a Bill scenario is made satisfactorily, you can call this API with a Bill scenario ID to generate the Bill
        estimate. Bill estimate calculates the pre-tax cost for your consolidated billing family, incorporating all
        modeled usage and commitments alongside existing usage and commitments from your most recent completed
        anniversary bill, with any applicable discounts applied.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#CreateBillEstimate"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_bill_estimate_error_mapper,
            request_options=request_options,
        )

    async def delete_bill_estimate(
        self,
        x_amz_target: XAmzTargetDeleteBillEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBillEstimateErrorBody]:
        """Deletes an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#DeleteBillEstimate"),
            headers=[
                param[XAmzTargetDeleteBillEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_bill_estimate_error_mapper,
            request_options=request_options,
        )

    async def get_bill_estimate(
        self, x_amz_target: XAmzTargetGetBillEstimateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillEstimateErrorBody]:
        """Retrieves details of a specific bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#GetBillEstimate"),
            headers=[
                param[XAmzTargetGetBillEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_bill_estimate_error_mapper,
            request_options=request_options,
        )

    async def list_bill_estimates(
        self,
        x_amz_target: XAmzTargetListBillEstimatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillEstimatesErrorBody]:
        """Lists all bill estimates for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#ListBillEstimates"),
            headers=[
                param[XAmzTargetListBillEstimatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_estimates_error_mapper,
            request_options=request_options,
        )

    async def update_bill_estimate(
        self,
        x_amz_target: XAmzTargetUpdateBillEstimateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBillEstimateErrorBody]:
        """Updates an existing bill estimate.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#UpdateBillEstimate"),
            headers=[
                param[XAmzTargetUpdateBillEstimateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_bill_estimate_error_mapper,
            request_options=request_options,
        )
