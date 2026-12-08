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
from ..errors.associate_contract_error import AssociateContractErrorBody, associate_contract_error_mapper
from ..errors.disassociate_contract_error import DisassociateContractErrorBody, disassociate_contract_error_mapper
from ..errors.list_contracts_error import ListContractsErrorBody, list_contracts_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_contract_api import (
    XAmzTargetAwsCostExplorerServiceContractApiOrStr,
)
from ..models.enums.x_amz_target_disassociate_contract import XAmzTargetDisassociateContractOrStr
from ..models.enums.x_amz_target_list_contracts import XAmzTargetListContractsOrStr
from ..server.server import Server


class Contract:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContractWithRawResponse(client, server, auth)

    def associate_contract(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web
        Services. This operation associates a private pricing contract with the caller's Amazon Web Services account.
        The caller must be a payer (management) account listed on the contract. This operation is idempotent, so
        retrying a request that already succeeded is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_contract(x_amz_target, request_options=request_options))

    def disassociate_contract(
        self, x_amz_target: XAmzTargetDisassociateContractOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes the association between a private pricing contract and your Amazon Web Services account. The account
        must have been associated with the contract previously. This operation is idempotent, so retrying is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disassociate_contract(x_amz_target, request_options=request_options))

    def list_contracts(
        self, x_amz_target: XAmzTargetListContractsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of.
        This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_contracts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ContractWithRawResponse:
        return self._with_raw_response


class AsyncContract:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContractWithRawResponse(client, server, auth)

    async def associate_contract(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web
        Services. This operation associates a private pricing contract with the caller's Amazon Web Services account.
        The caller must be a payer (management) account listed on the contract. This operation is idempotent, so
        retrying a request that already succeeded is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_contract(x_amz_target, request_options=request_options))

    async def disassociate_contract(
        self,
        x_amz_target: XAmzTargetDisassociateContractOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between a private pricing contract and your Amazon Web Services account. The account
        must have been associated with the contract previously. This operation is idempotent, so retrying is safe.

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
            await self._with_raw_response.disassociate_contract(x_amz_target, request_options=request_options)
        )

    async def list_contracts(
        self, x_amz_target: XAmzTargetListContractsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of.
        This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_contracts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncContractWithRawResponse:
        return self._with_raw_response


class ContractWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_contract(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateContractErrorBody]:
        """Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web
        Services. This operation associates a private pricing contract with the caller's Amazon Web Services account.
        The caller must be a payer (management) account listed on the contract. This operation is idempotent, so
        retrying a request that already succeeded is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#AssociateContract"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceContractApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_contract_error_mapper,
            request_options=request_options,
        )

    def disassociate_contract(
        self, x_amz_target: XAmzTargetDisassociateContractOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DisassociateContractErrorBody]:
        """Removes the association between a private pricing contract and your Amazon Web Services account. The account
        must have been associated with the contract previously. This operation is idempotent, so retrying is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#DisassociateContract"),
            headers=[
                param[XAmzTargetDisassociateContractOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_contract_error_mapper,
            request_options=request_options,
        )

    def list_contracts(
        self, x_amz_target: XAmzTargetListContractsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListContractsErrorBody]:
        """Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of.
        This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#ListContracts"),
            headers=[
                param[XAmzTargetListContractsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contracts_error_mapper,
            request_options=request_options,
        )


class AsyncContractWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_contract(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceContractApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateContractErrorBody]:
        """Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web
        Services. This operation associates a private pricing contract with the caller's Amazon Web Services account.
        The caller must be a payer (management) account listed on the contract. This operation is idempotent, so
        retrying a request that already succeeded is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#AssociateContract"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceContractApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_contract_error_mapper,
            request_options=request_options,
        )

    async def disassociate_contract(
        self,
        x_amz_target: XAmzTargetDisassociateContractOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateContractErrorBody]:
        """Removes the association between a private pricing contract and your Amazon Web Services account. The account
        must have been associated with the contract previously. This operation is idempotent, so retrying is safe.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#DisassociateContract"),
            headers=[
                param[XAmzTargetDisassociateContractOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_contract_error_mapper,
            request_options=request_options,
        )

    async def list_contracts(
        self, x_amz_target: XAmzTargetListContractsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListContractsErrorBody]:
        """Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of.
        This operation is read-only and paginated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_billing_view_api("/#ListContracts"),
            headers=[
                param[XAmzTargetListContractsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contracts_error_mapper,
            request_options=request_options,
        )
