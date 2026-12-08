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
from ..errors.cancel_contractual_investment_attestation_error import (
    CancelContractualInvestmentAttestationErrorBody,
    cancel_contractual_investment_attestation_error_mapper,
)
from ..errors.create_contractual_investment_attestation_error import (
    CreateContractualInvestmentAttestationErrorBody,
    create_contractual_investment_attestation_error_mapper,
)
from ..errors.list_contractual_investment_attestations_error import (
    ListContractualInvestmentAttestationsErrorBody,
    list_contractual_investment_attestations_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_contractual_investment_attestation_api import (
    XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr,
)
from ..models.enums.x_amz_target_create_contractual_investment_attestation import (
    XAmzTargetCreateContractualInvestmentAttestationOrStr,
)
from ..models.enums.x_amz_target_list_contractual_investment_attestations import (
    XAmzTargetListContractualInvestmentAttestationsOrStr,
)
from ..server.server import Server


class ContractualInvestmentAttestation:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContractualInvestmentAttestationWithRawResponse(client, server, auth)

    def cancel_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can
        cancel an attestation only while it is still pending (its isCancellable value is true).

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
            self._with_raw_response.cancel_contractual_investment_attestation(
                x_amz_target, request_options=request_options
            ),
        )

    def create_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetCreateContractualInvestmentAttestationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an attestation that claims an investment award for a completed milestone or outcome within a private
        pricing contract. Supply a clientToken to make the request idempotent so a safe retry does not create a
        duplicate attestation. This operation starts an asynchronous review and returns an attestationId while the
        attestation is pending.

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
            self._with_raw_response.create_contractual_investment_attestation(
                x_amz_target, request_options=request_options
            ),
        )

    def list_contractual_investment_attestations(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentAttestationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the investment attestations submitted under a specific private pricing contract. Use this operation to
        track attestation status, including the terminal statuses DISBURSED, REJECTED, and CANCELLED. This operation is
        read-only and paginated.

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
            self._with_raw_response.list_contractual_investment_attestations(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ContractualInvestmentAttestationWithRawResponse:
        return self._with_raw_response


class AsyncContractualInvestmentAttestation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContractualInvestmentAttestationWithRawResponse(client, server, auth)

    async def cancel_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can
        cancel an attestation only while it is still pending (its isCancellable value is true).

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
            await self._with_raw_response.cancel_contractual_investment_attestation(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetCreateContractualInvestmentAttestationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an attestation that claims an investment award for a completed milestone or outcome within a private
        pricing contract. Supply a clientToken to make the request idempotent so a safe retry does not create a
        duplicate attestation. This operation starts an asynchronous review and returns an attestationId while the
        attestation is pending.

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
            await self._with_raw_response.create_contractual_investment_attestation(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_contractual_investment_attestations(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentAttestationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the investment attestations submitted under a specific private pricing contract. Use this operation to
        track attestation status, including the terminal statuses DISBURSED, REJECTED, and CANCELLED. This operation is
        read-only and paginated.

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
            await self._with_raw_response.list_contractual_investment_attestations(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContractualInvestmentAttestationWithRawResponse:
        return self._with_raw_response


class ContractualInvestmentAttestationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelContractualInvestmentAttestationErrorBody]:
        """Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can
        cancel an attestation only while it is still pending (its isCancellable value is true).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#CancelContractualInvestmentAttestation"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=cancel_contractual_investment_attestation_error_mapper,
            request_options=request_options,
        )

    def create_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetCreateContractualInvestmentAttestationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContractualInvestmentAttestationErrorBody]:
        """Creates an attestation that claims an investment award for a completed milestone or outcome within a private
        pricing contract. Supply a clientToken to make the request idempotent so a safe retry does not create a
        duplicate attestation. This operation starts an asynchronous review and returns an attestationId while the
        attestation is pending.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#CreateContractualInvestmentAttestation"
            ),
            headers=[
                param[XAmzTargetCreateContractualInvestmentAttestationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_contractual_investment_attestation_error_mapper,
            request_options=request_options,
        )

    def list_contractual_investment_attestations(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentAttestationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContractualInvestmentAttestationsErrorBody]:
        """Lists the investment attestations submitted under a specific private pricing contract. Use this operation to
        track attestation status, including the terminal statuses DISBURSED, REJECTED, and CANCELLED. This operation is
        read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListContractualInvestmentAttestations"
            ),
            headers=[
                param[XAmzTargetListContractualInvestmentAttestationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contractual_investment_attestations_error_mapper,
            request_options=request_options,
        )


class AsyncContractualInvestmentAttestationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def cancel_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CancelContractualInvestmentAttestationErrorBody]:
        """Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can
        cancel an attestation only while it is still pending (its isCancellable value is true).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#CancelContractualInvestmentAttestation"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=cancel_contractual_investment_attestation_error_mapper,
            request_options=request_options,
        )

    async def create_contractual_investment_attestation(
        self,
        x_amz_target: XAmzTargetCreateContractualInvestmentAttestationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContractualInvestmentAttestationErrorBody]:
        """Creates an attestation that claims an investment award for a completed milestone or outcome within a private
        pricing contract. Supply a clientToken to make the request idempotent so a safe retry does not create a
        duplicate attestation. This operation starts an asynchronous review and returns an attestationId while the
        attestation is pending.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#CreateContractualInvestmentAttestation"
            ),
            headers=[
                param[XAmzTargetCreateContractualInvestmentAttestationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_contractual_investment_attestation_error_mapper,
            request_options=request_options,
        )

    async def list_contractual_investment_attestations(
        self,
        x_amz_target: XAmzTargetListContractualInvestmentAttestationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContractualInvestmentAttestationsErrorBody]:
        """Lists the investment attestations submitted under a specific private pricing contract. Use this operation to
        track attestation status, including the terminal statuses DISBURSED, REJECTED, and CANCELLED. This operation is
        read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api(
                "/#ListContractualInvestmentAttestations"
            ),
            headers=[
                param[XAmzTargetListContractualInvestmentAttestationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contractual_investment_attestations_error_mapper,
            request_options=request_options,
        )
