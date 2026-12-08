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
from ..errors.create_cost_category_definition_error import (
    CreateCostCategoryDefinitionErrorBody,
    create_cost_category_definition_error_mapper,
)
from ..errors.get_cost_categories_error import GetCostCategoriesErrorBody, get_cost_categories_error_mapper
from ..errors.list_cost_category_definitions_error import (
    ListCostCategoryDefinitionsErrorBody,
    list_cost_category_definitions_error_mapper,
)
from ..models.enums.x_amz_target_aws_cost_explorer_service_cost_categories_api import (
    XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr,
)
from ..models.enums.x_amz_target_create_cost_category_definition import XAmzTargetCreateCostCategoryDefinitionOrStr
from ..models.enums.x_amz_target_list_cost_category_definitions import XAmzTargetListCostCategoryDefinitionsOrStr
from ..server.server import Server


class CostCategories:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CostCategoriesWithRawResponse(client, server, auth)

    def create_cost_category_definition(
        self,
        x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cost category with the requested name and rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_cost_category_definition(x_amz_target, request_options=request_options)
        )

    def get_cost_categories(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves an array of cost category names and values incurred cost. If some cost category names and values
        are not associated with any cost, they will not be returned by this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_cost_categories(x_amz_target, request_options=request_options))

    def list_cost_category_definitions(
        self,
        x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the name, Amazon Resource Name (ARN), NumberOfRules and effective dates of all cost categories
        defined in the account. You have the option to use EffectiveOn and SupportedResourceTypes to return a list of
        cost categories that were active on a specific date. If there is no EffectiveOn specified, you’ll see cost
        categories that are effective on the current date. If cost category is still effective, EffectiveEnd is omitted
        in the response. ListCostCategoryDefinitions supports pagination. The request can have a MaxResults range up to
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_cost_category_definitions(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CostCategoriesWithRawResponse:
        return self._with_raw_response


class AsyncCostCategories:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCostCategoriesWithRawResponse(client, server, auth)

    async def create_cost_category_definition(
        self,
        x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new cost category with the requested name and rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_cost_category_definition(x_amz_target, request_options=request_options)
        )

    async def get_cost_categories(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves an array of cost category names and values incurred cost. If some cost category names and values
        are not associated with any cost, they will not be returned by this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BillExpirationException; BillingViewHealthStatusException; DataUnavailableException;
                InvalidNextTokenException; LimitExceededException; RequestChangedException ResourceNotFoundException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_cost_categories(x_amz_target, request_options=request_options))

    async def list_cost_category_definitions(
        self,
        x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the name, Amazon Resource Name (ARN), NumberOfRules and effective dates of all cost categories
        defined in the account. You have the option to use EffectiveOn and SupportedResourceTypes to return a list of
        cost categories that were active on a specific date. If there is no EffectiveOn specified, you’ll see cost
        categories that are effective on the current date. If cost category is still effective, EffectiveEnd is omitted
        in the response. ListCostCategoryDefinitions supports pagination. The request can have a MaxResults range up to
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_cost_category_definitions(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCostCategoriesWithRawResponse:
        return self._with_raw_response


class CostCategoriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cost_category_definition(
        self,
        x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCostCategoryDefinitionErrorBody]:
        """Creates a new cost category with the requested name and rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCostCategoryDefinition"),
            headers=[
                param[XAmzTargetCreateCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cost_category_definition_error_mapper,
            request_options=request_options,
        )

    def get_cost_categories(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostCategoriesErrorBody]:
        """Retrieves an array of cost category names and values incurred cost. If some cost category names and values
        are not associated with any cost, they will not be returned by this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostCategories"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cost_categories_error_mapper,
            request_options=request_options,
        )

    def list_cost_category_definitions(
        self,
        x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostCategoryDefinitionsErrorBody]:
        """Returns the name, Amazon Resource Name (ARN), NumberOfRules and effective dates of all cost categories
        defined in the account. You have the option to use EffectiveOn and SupportedResourceTypes to return a list of
        cost categories that were active on a specific date. If there is no EffectiveOn specified, you’ll see cost
        categories that are effective on the current date. If cost category is still effective, EffectiveEnd is omitted
        in the response. ListCostCategoryDefinitions supports pagination. The request can have a MaxResults range up to
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostCategoryDefinitions"),
            headers=[
                param[XAmzTargetListCostCategoryDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_cost_category_definitions_error_mapper,
            request_options=request_options,
        )


class AsyncCostCategoriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cost_category_definition(
        self,
        x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCostCategoryDefinitionErrorBody]:
        """Creates a new cost category with the requested name and rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCostCategoryDefinition"),
            headers=[
                param[XAmzTargetCreateCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cost_category_definition_error_mapper,
            request_options=request_options,
        )

    async def get_cost_categories(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCostCategoriesErrorBody]:
        """Retrieves an array of cost category names and values incurred cost. If some cost category names and values
        are not associated with any cost, they will not be returned by this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCostCategories"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cost_categories_error_mapper,
            request_options=request_options,
        )

    async def list_cost_category_definitions(
        self,
        x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostCategoryDefinitionsErrorBody]:
        """Returns the name, Amazon Resource Name (ARN), NumberOfRules and effective dates of all cost categories
        defined in the account. You have the option to use EffectiveOn and SupportedResourceTypes to return a list of
        cost categories that were active on a specific date. If there is no EffectiveOn specified, you’ll see cost
        categories that are effective on the current date. If cost category is still effective, EffectiveEnd is omitted
        in the response. ListCostCategoryDefinitions supports pagination. The request can have a MaxResults range up to
        100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostCategoryDefinitions"),
            headers=[
                param[XAmzTargetListCostCategoryDefinitionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_cost_category_definitions_error_mapper,
            request_options=request_options,
        )
