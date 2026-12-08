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
from ..errors.create_cost_category_definition2_error import (
    CreateCostCategoryDefinition2ErrorBody,
    create_cost_category_definition2_error_mapper,
)
from ..errors.delete_cost_category_definition_error import (
    DeleteCostCategoryDefinitionErrorBody,
    delete_cost_category_definition_error_mapper,
)
from ..errors.describe_cost_category_definition_error import (
    DescribeCostCategoryDefinitionErrorBody,
    describe_cost_category_definition_error_mapper,
)
from ..errors.list_cost_category_definitions2_error import (
    ListCostCategoryDefinitions2ErrorBody,
    list_cost_category_definitions2_error_mapper,
)
from ..errors.update_cost_category_definition_error import (
    UpdateCostCategoryDefinitionErrorBody,
    update_cost_category_definition_error_mapper,
)
from ..models.enums.x_amz_target_create_cost_category_definition import XAmzTargetCreateCostCategoryDefinitionOrStr
from ..models.enums.x_amz_target_delete_cost_category_definition import XAmzTargetDeleteCostCategoryDefinitionOrStr
from ..models.enums.x_amz_target_describe_cost_category_definition import XAmzTargetDescribeCostCategoryDefinitionOrStr
from ..models.enums.x_amz_target_list_cost_category_definitions import XAmzTargetListCostCategoryDefinitionsOrStr
from ..models.enums.x_amz_target_update_cost_category_definition import XAmzTargetUpdateCostCategoryDefinitionOrStr
from ..server.server import Server


class CostCategoryDefinition:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CostCategoryDefinitionWithRawResponse(client, server, auth)

    def create_cost_category_definition2(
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
            self._with_raw_response.create_cost_category_definition2(x_amz_target, request_options=request_options)
        )

    def delete_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDeleteCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost
        category.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_cost_category_definition(x_amz_target, request_options=request_options)
        )

    def describe_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDescribeCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category
        that's defined in the account. You have the option to use EffectiveOn to return a cost category that's active on
        a specific date. If there's no EffectiveOn specified, you see a Cost Category that's effective on the current
        date. If cost category is still effective, EffectiveEnd is omitted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_cost_category_definition(x_amz_target, request_options=request_options)
        )

    def list_cost_category_definitions2(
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
            self._with_raw_response.list_cost_category_definitions2(x_amz_target, request_options=request_options)
        )

    def update_cost_category_definition(
        self,
        x_amz_target: XAmzTargetUpdateCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing cost category. Changes made to the cost category rules will be used to categorize the
        current month’s expenses and future expenses. This won’t change categorization for the previous months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_cost_category_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CostCategoryDefinitionWithRawResponse:
        return self._with_raw_response


class AsyncCostCategoryDefinition:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCostCategoryDefinitionWithRawResponse(client, server, auth)

    async def create_cost_category_definition2(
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
            await self._with_raw_response.create_cost_category_definition2(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDeleteCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost
        category.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_cost_category_definition(x_amz_target, request_options=request_options)
        )

    async def describe_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDescribeCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category
        that's defined in the account. You have the option to use EffectiveOn to return a cost category that's active on
        a specific date. If there's no EffectiveOn specified, you see a Cost Category that's effective on the current
        date. If cost category is still effective, EffectiveEnd is omitted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_cost_category_definition(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_cost_category_definitions2(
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
            await self._with_raw_response.list_cost_category_definitions2(x_amz_target, request_options=request_options)
        )

    async def update_cost_category_definition(
        self,
        x_amz_target: XAmzTargetUpdateCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing cost category. Changes made to the cost category rules will be used to categorize the
        current month’s expenses and future expenses. This won’t change categorization for the previous months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_cost_category_definition(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCostCategoryDefinitionWithRawResponse:
        return self._with_raw_response


class CostCategoryDefinitionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cost_category_definition2(
        self,
        x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCostCategoryDefinition2ErrorBody]:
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
            error_mapper=create_cost_category_definition2_error_mapper,
            request_options=request_options,
        )

    def delete_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDeleteCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCostCategoryDefinitionErrorBody]:
        """Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost
        category.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCostCategoryDefinition"),
            headers=[
                param[XAmzTargetDeleteCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cost_category_definition_error_mapper,
            request_options=request_options,
        )

    def describe_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDescribeCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCostCategoryDefinitionErrorBody]:
        """Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category
        that's defined in the account. You have the option to use EffectiveOn to return a cost category that's active on
        a specific date. If there's no EffectiveOn specified, you see a Cost Category that's effective on the current
        date. If cost category is still effective, EffectiveEnd is omitted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCostCategoryDefinition"),
            headers=[
                param[XAmzTargetDescribeCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_cost_category_definition_error_mapper,
            request_options=request_options,
        )

    def list_cost_category_definitions2(
        self,
        x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostCategoryDefinitions2ErrorBody]:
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
            error_mapper=list_cost_category_definitions2_error_mapper,
            request_options=request_options,
        )

    def update_cost_category_definition(
        self,
        x_amz_target: XAmzTargetUpdateCostCategoryDefinitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCostCategoryDefinitionErrorBody]:
        """Updates an existing cost category. Changes made to the cost category rules will be used to categorize the
        current month’s expenses and future expenses. This won’t change categorization for the previous months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCostCategoryDefinition"),
            headers=[
                param[XAmzTargetUpdateCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_cost_category_definition_error_mapper,
            request_options=request_options,
        )


class AsyncCostCategoryDefinitionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cost_category_definition2(
        self,
        x_amz_target: XAmzTargetCreateCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCostCategoryDefinition2ErrorBody]:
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
            error_mapper=create_cost_category_definition2_error_mapper,
            request_options=request_options,
        )

    async def delete_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDeleteCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCostCategoryDefinitionErrorBody]:
        """Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost
        category.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCostCategoryDefinition"),
            headers=[
                param[XAmzTargetDeleteCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cost_category_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_cost_category_definition(
        self,
        x_amz_target: XAmzTargetDescribeCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeCostCategoryDefinitionErrorBody]:
        """Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category
        that's defined in the account. You have the option to use EffectiveOn to return a cost category that's active on
        a specific date. If there's no EffectiveOn specified, you see a Cost Category that's effective on the current
        date. If cost category is still effective, EffectiveEnd is omitted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeCostCategoryDefinition"),
            headers=[
                param[XAmzTargetDescribeCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_cost_category_definition_error_mapper,
            request_options=request_options,
        )

    async def list_cost_category_definitions2(
        self,
        x_amz_target: XAmzTargetListCostCategoryDefinitionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostCategoryDefinitions2ErrorBody]:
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
            error_mapper=list_cost_category_definitions2_error_mapper,
            request_options=request_options,
        )

    async def update_cost_category_definition(
        self,
        x_amz_target: XAmzTargetUpdateCostCategoryDefinitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateCostCategoryDefinitionErrorBody]:
        """Updates an existing cost category. Changes made to the cost category rules will be used to categorize the
        current month’s expenses and future expenses. This won’t change categorization for the previous months.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCostCategoryDefinition"),
            headers=[
                param[XAmzTargetUpdateCostCategoryDefinitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_cost_category_definition_error_mapper,
            request_options=request_options,
        )
