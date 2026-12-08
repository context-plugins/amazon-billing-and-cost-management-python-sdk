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
from ..errors.create_procurement_portal_preference_error import (
    CreateProcurementPortalPreferenceErrorBody,
    create_procurement_portal_preference_error_mapper,
)
from ..errors.delete_procurement_portal_preference_error import (
    DeleteProcurementPortalPreferenceErrorBody,
    delete_procurement_portal_preference_error_mapper,
)
from ..errors.get_procurement_portal_preference_error import (
    GetProcurementPortalPreferenceErrorBody,
    get_procurement_portal_preference_error_mapper,
)
from ..errors.list_procurement_portal_preferences_error import (
    ListProcurementPortalPreferencesErrorBody,
    list_procurement_portal_preferences_error_mapper,
)
from ..errors.put_procurement_portal_preference_error import (
    PutProcurementPortalPreferenceErrorBody,
    put_procurement_portal_preference_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_procurement_portal_preference_api import (
    XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
)
from ..models.enums.x_amz_target_delete_procurement_portal_preference import (
    XAmzTargetDeleteProcurementPortalPreferenceOrStr,
)
from ..models.enums.x_amz_target_get_procurement_portal_preference import XAmzTargetGetProcurementPortalPreferenceOrStr
from ..models.enums.x_amz_target_list_procurement_portal_preferences import (
    XAmzTargetListProcurementPortalPreferencesOrStr,
)
from ..models.enums.x_amz_target_put_procurement_portal_preference import XAmzTargetPutProcurementPortalPreferenceOrStr
from ..server.server import Server


class ProcurementPortalPreferenceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProcurementPortalPreferenceApiWithRawResponse(client, server, auth)

    def create_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Creates a procurement portal preference configuration for e-invoice delivery
        and purchase order retrieval. This preference defines how invoices are delivered to a procurement portal and how
        purchase orders are retrieved.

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
            self._with_raw_response.create_procurement_portal_preference(x_amz_target, request_options=request_options)
        )

    def delete_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetDeleteProcurementPortalPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Deletes an existing procurement portal preference. This action cannot be
        undone. Active e-invoice delivery and PO retrieval configurations will be terminated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_procurement_portal_preference(x_amz_target, request_options=request_options)
        )

    def get_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetGetProcurementPortalPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves the details of a specific procurement portal preference
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_procurement_portal_preference(x_amz_target, request_options=request_options)
        )

    def list_procurement_portal_preferences(
        self,
        x_amz_target: XAmzTargetListProcurementPortalPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves a list of procurement portal preferences associated with the
        Amazon Web Services account.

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
            self._with_raw_response.list_procurement_portal_preferences(x_amz_target, request_options=request_options)
        )

    def put_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetPutProcurementPortalPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates an existing procurement portal preference configuration. This
        operation can modify settings for e-invoice delivery and purchase order retrieval.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_procurement_portal_preference(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ProcurementPortalPreferenceApiWithRawResponse:
        return self._with_raw_response


class AsyncProcurementPortalPreferenceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProcurementPortalPreferenceApiWithRawResponse(client, server, auth)

    async def create_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Creates a procurement portal preference configuration for e-invoice delivery
        and purchase order retrieval. This preference defines how invoices are delivered to a procurement portal and how
        purchase orders are retrieved.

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
            await self._with_raw_response.create_procurement_portal_preference(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetDeleteProcurementPortalPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Deletes an existing procurement portal preference. This action cannot be
        undone. Active e-invoice delivery and PO retrieval configurations will be terminated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_procurement_portal_preference(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetGetProcurementPortalPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves the details of a specific procurement portal preference
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_procurement_portal_preference(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_procurement_portal_preferences(
        self,
        x_amz_target: XAmzTargetListProcurementPortalPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves a list of procurement portal preferences associated with the
        Amazon Web Services account.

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
            await self._with_raw_response.list_procurement_portal_preferences(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetPutProcurementPortalPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates an existing procurement portal preference configuration. This
        operation can modify settings for e-invoice delivery and purchase order retrieval.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_procurement_portal_preference(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProcurementPortalPreferenceApiWithRawResponse:
        return self._with_raw_response


class ProcurementPortalPreferenceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Creates a procurement portal preference configuration for e-invoice delivery
        and purchase order retrieval. This preference defines how invoices are delivered to a procurement portal and how
        purchase orders are retrieved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#CreateProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )

    def delete_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetDeleteProcurementPortalPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Deletes an existing procurement portal preference. This action cannot be
        undone. Active e-invoice delivery and PO retrieval configurations will be terminated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#DeleteProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetDeleteProcurementPortalPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )

    def get_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetGetProcurementPortalPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves the details of a specific procurement portal preference
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#GetProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetGetProcurementPortalPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )

    def list_procurement_portal_preferences(
        self,
        x_amz_target: XAmzTargetListProcurementPortalPreferencesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProcurementPortalPreferencesErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves a list of procurement portal preferences associated with the
        Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#ListProcurementPortalPreferences"
            ),
            headers=[
                param[XAmzTargetListProcurementPortalPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_procurement_portal_preferences_error_mapper,
            request_options=request_options,
        )

    def put_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetPutProcurementPortalPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates an existing procurement portal preference configuration. This
        operation can modify settings for e-invoice delivery and purchase order retrieval.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#PutProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetPutProcurementPortalPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )


class AsyncProcurementPortalPreferenceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Creates a procurement portal preference configuration for e-invoice delivery
        and purchase order retrieval. This preference defines how invoices are delivered to a procurement portal and how
        purchase orders are retrieved.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#CreateProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceProcurementPortalPreferenceApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )

    async def delete_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetDeleteProcurementPortalPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Deletes an existing procurement portal preference. This action cannot be
        undone. Active e-invoice delivery and PO retrieval configurations will be terminated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#DeleteProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetDeleteProcurementPortalPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )

    async def get_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetGetProcurementPortalPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves the details of a specific procurement portal preference
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#GetProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetGetProcurementPortalPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )

    async def list_procurement_portal_preferences(
        self,
        x_amz_target: XAmzTargetListProcurementPortalPreferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListProcurementPortalPreferencesErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Retrieves a list of procurement portal preferences associated with the
        Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#ListProcurementPortalPreferences"
            ),
            headers=[
                param[XAmzTargetListProcurementPortalPreferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_procurement_portal_preferences_error_mapper,
            request_options=request_options,
        )

    async def put_procurement_portal_preference(
        self,
        x_amz_target: XAmzTargetPutProcurementPortalPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutProcurementPortalPreferenceErrorBody]:
        """This feature API is subject to changing at any time. For more information, see the Amazon Web Services
        Service Terms (Betas and Previews). Updates an existing procurement portal preference configuration. This
        operation can modify settings for e-invoice delivery and purchase order retrieval.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_invoice_unit_api(
                "/#PutProcurementPortalPreference"
            ),
            headers=[
                param[XAmzTargetPutProcurementPortalPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_procurement_portal_preference_error_mapper,
            request_options=request_options,
        )
