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
from ..errors.create_invoice_unit_error import CreateInvoiceUnitErrorBody, create_invoice_unit_error_mapper
from ..errors.delete_invoice_unit_error import DeleteInvoiceUnitErrorBody, delete_invoice_unit_error_mapper
from ..errors.get_invoice_unit_error import GetInvoiceUnitErrorBody, get_invoice_unit_error_mapper
from ..errors.list_invoice_units_error import ListInvoiceUnitsErrorBody, list_invoice_units_error_mapper
from ..errors.update_invoice_unit_error import UpdateInvoiceUnitErrorBody, update_invoice_unit_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_invoice_unit_api import (
    XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr,
)
from ..models.enums.x_amz_target_delete_invoice_unit import XAmzTargetDeleteInvoiceUnitOrStr
from ..models.enums.x_amz_target_get_invoice_unit import XAmzTargetGetInvoiceUnitOrStr
from ..models.enums.x_amz_target_list_invoice_units import XAmzTargetListInvoiceUnitsOrStr
from ..models.enums.x_amz_target_update_invoice_unit import XAmzTargetUpdateInvoiceUnitOrStr
from ..server.server import Server


class InvoiceUnitApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InvoiceUnitApiWithRawResponse(client, server, auth)

    def create_invoice_unit(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This creates a new invoice unit with the provided definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_invoice_unit(x_amz_target, request_options=request_options))

    def delete_invoice_unit(
        self, x_amz_target: XAmzTargetDeleteInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This deletes an invoice unit with the provided invoice unit ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_invoice_unit(x_amz_target, request_options=request_options))

    def get_invoice_unit(
        self, x_amz_target: XAmzTargetGetInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This retrieves the invoice unit definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_invoice_unit(x_amz_target, request_options=request_options))

    def list_invoice_units(
        self, x_amz_target: XAmzTargetListInvoiceUnitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This fetches a list of all invoice unit definitions for a given account, as of the provided AsOf date.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_invoice_units(x_amz_target, request_options=request_options))

    def update_invoice_unit(
        self, x_amz_target: XAmzTargetUpdateInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """You can update the invoice unit configuration at any time, and Amazon Web Services will use the latest
        configuration at the end of the month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_invoice_unit(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InvoiceUnitApiWithRawResponse:
        return self._with_raw_response


class AsyncInvoiceUnitApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInvoiceUnitApiWithRawResponse(client, server, auth)

    async def create_invoice_unit(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This creates a new invoice unit with the provided definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_invoice_unit(x_amz_target, request_options=request_options))

    async def delete_invoice_unit(
        self,
        x_amz_target: XAmzTargetDeleteInvoiceUnitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This deletes an invoice unit with the provided invoice unit ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_invoice_unit(x_amz_target, request_options=request_options))

    async def get_invoice_unit(
        self, x_amz_target: XAmzTargetGetInvoiceUnitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This retrieves the invoice unit definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_invoice_unit(x_amz_target, request_options=request_options))

    async def list_invoice_units(
        self, x_amz_target: XAmzTargetListInvoiceUnitsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This fetches a list of all invoice unit definitions for a given account, as of the provided AsOf date.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_invoice_units(x_amz_target, request_options=request_options))

    async def update_invoice_unit(
        self,
        x_amz_target: XAmzTargetUpdateInvoiceUnitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can update the invoice unit configuration at any time, and Amazon Web Services will use the latest
        configuration at the end of the month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_invoice_unit(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInvoiceUnitApiWithRawResponse:
        return self._with_raw_response


class InvoiceUnitApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_invoice_unit(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInvoiceUnitErrorBody]:
        """This creates a new invoice unit with the provided definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#CreateInvoiceUnit"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_invoice_unit_error_mapper,
            request_options=request_options,
        )

    def delete_invoice_unit(
        self, x_amz_target: XAmzTargetDeleteInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteInvoiceUnitErrorBody]:
        """This deletes an invoice unit with the provided invoice unit ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#DeleteInvoiceUnit"),
            headers=[
                param[XAmzTargetDeleteInvoiceUnitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_invoice_unit_error_mapper,
            request_options=request_options,
        )

    def get_invoice_unit(
        self, x_amz_target: XAmzTargetGetInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInvoiceUnitErrorBody]:
        """This retrieves the invoice unit definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#GetInvoiceUnit"),
            headers=[
                param[XAmzTargetGetInvoiceUnitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_invoice_unit_error_mapper,
            request_options=request_options,
        )

    def list_invoice_units(
        self, x_amz_target: XAmzTargetListInvoiceUnitsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInvoiceUnitsErrorBody]:
        """This fetches a list of all invoice unit definitions for a given account, as of the provided AsOf date.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#ListInvoiceUnits"),
            headers=[
                param[XAmzTargetListInvoiceUnitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_invoice_units_error_mapper,
            request_options=request_options,
        )

    def update_invoice_unit(
        self, x_amz_target: XAmzTargetUpdateInvoiceUnitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateInvoiceUnitErrorBody]:
        """You can update the invoice unit configuration at any time, and Amazon Web Services will use the latest
        configuration at the end of the month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#UpdateInvoiceUnit"),
            headers=[
                param[XAmzTargetUpdateInvoiceUnitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_invoice_unit_error_mapper,
            request_options=request_options,
        )


class AsyncInvoiceUnitApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_invoice_unit(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInvoiceUnitErrorBody]:
        """This creates a new invoice unit with the provided definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#CreateInvoiceUnit"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceInvoiceUnitApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_invoice_unit_error_mapper,
            request_options=request_options,
        )

    async def delete_invoice_unit(
        self,
        x_amz_target: XAmzTargetDeleteInvoiceUnitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInvoiceUnitErrorBody]:
        """This deletes an invoice unit with the provided invoice unit ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#DeleteInvoiceUnit"),
            headers=[
                param[XAmzTargetDeleteInvoiceUnitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_invoice_unit_error_mapper,
            request_options=request_options,
        )

    async def get_invoice_unit(
        self, x_amz_target: XAmzTargetGetInvoiceUnitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetInvoiceUnitErrorBody]:
        """This retrieves the invoice unit definition.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#GetInvoiceUnit"),
            headers=[
                param[XAmzTargetGetInvoiceUnitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_invoice_unit_error_mapper,
            request_options=request_options,
        )

    async def list_invoice_units(
        self, x_amz_target: XAmzTargetListInvoiceUnitsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInvoiceUnitsErrorBody]:
        """This fetches a list of all invoice unit definitions for a given account, as of the provided AsOf date.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#ListInvoiceUnits"),
            headers=[
                param[XAmzTargetListInvoiceUnitsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_invoice_units_error_mapper,
            request_options=request_options,
        )

    async def update_invoice_unit(
        self,
        x_amz_target: XAmzTargetUpdateInvoiceUnitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInvoiceUnitErrorBody]:
        """You can update the invoice unit configuration at any time, and Amazon Web Services will use the latest
        configuration at the end of the month.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api("/#UpdateInvoiceUnit"),
            headers=[
                param[XAmzTargetUpdateInvoiceUnitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_invoice_unit_error_mapper,
            request_options=request_options,
        )
