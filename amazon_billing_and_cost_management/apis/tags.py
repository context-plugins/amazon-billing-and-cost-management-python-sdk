from __future__ import annotations

from typing import Any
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
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_tags_error import GetTagsErrorBody, get_tags_error_mapper
from ..errors.list_cost_allocation_tags_error import (
    ListCostAllocationTagsErrorBody,
    list_cost_allocation_tags_error_mapper,
)
from ..errors.list_tags_for_resource_aws_cost_explorer_service_tags_api_error import (
    ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody,
    list_tags_for_resource_aws_cost_explorer_service_tags_api_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource2_error import TagResource2ErrorBody, tag_resource2_error_mapper
from ..errors.untag_resource2_error import UntagResource2ErrorBody, untag_resource2_error_mapper
from ..models.billingconductor_list_tags_for_resource_response import BillingconductorListTagsForResourceResponse
from ..models.enums.x_amz_target_aws_cost_explorer_service_tags_api import XAmzTargetAwsCostExplorerServiceTagsApiOrStr
from ..models.enums.x_amz_target_list_cost_allocation_tags import XAmzTargetListCostAllocationTagsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def get_tags(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Queries for available tag keys and tag values for a specified period. You can search the tag values for an
        arbitrary string.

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
        return unwrap(self._with_raw_response.get_tags(x_amz_target, request_options=request_options))

    def list_cost_allocation_tags(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Get a list of cost allocation tags. All inputs in the API are optional and serve as filters. By default, all
        cost allocation tags are returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_cost_allocation_tags(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def list_tags_for_resource_aws_cost_explorer_service_tags_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> BillingconductorListTagsForResourceResponse:
        """A list the tags for a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) that identifies the resource to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_aws_cost_explorer_service_tags_api(
                resource_arn, request_options=request_options
            ),
        )

    def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource2(resource_arn, body=body, request_options=request_options))

    def untag_resource2(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource2(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def get_tags(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Queries for available tag keys and tag values for a specified period. You can search the tag values for an
        arbitrary string.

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
        return unwrap(await self._with_raw_response.get_tags(x_amz_target, request_options=request_options))

    async def list_cost_allocation_tags(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Get a list of cost allocation tags. All inputs in the API are optional and serve as filters. By default, all
        cost allocation tags are returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_cost_allocation_tags(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource_aws_cost_explorer_service_tags_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BillingconductorListTagsForResourceResponse:
        """A list the tags for a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) that identifies the resource to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_aws_cost_explorer_service_tags_api(
                resource_arn, request_options=request_options
            ),
        )

    async def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource2(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource2(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BillingconductorValidationException |
                BillingconductorAccessDeniedException | BillingconductorResourceNotFoundException |
                BillingconductorThrottlingException | BillingconductorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource2(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_tags(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTagsErrorBody]:
        """Queries for available tag keys and tag values for a specified period. You can search the tag values for an
        arbitrary string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTags"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_tags_error_mapper,
            request_options=request_options,
        )

    def list_cost_allocation_tags(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostAllocationTagsErrorBody]:
        """Get a list of cost allocation tags. All inputs in the API are optional and serve as filters. By default, all
        cost allocation tags are returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostAllocationTags"),
            headers=[
                param[XAmzTargetListCostAllocationTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_cost_allocation_tags_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_aws_cost_explorer_service_tags_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        BillingconductorListTagsForResourceResponse, ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody
    ]:
        """A list the tags for a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) that identifies the resource to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BillingconductorListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_aws_cost_explorer_service_tags_api_error_mapper,
            request_options=request_options,
        )

    def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource2ErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    def untag_resource2(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_tags(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTagsErrorBody]:
        """Queries for available tag keys and tag values for a specified period. You can search the tag values for an
        arbitrary string.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetTags"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_tags_error_mapper,
            request_options=request_options,
        )

    async def list_cost_allocation_tags(
        self,
        x_amz_target: XAmzTargetListCostAllocationTagsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCostAllocationTagsErrorBody]:
        """Get a list of cost allocation tags. All inputs in the API are optional and serve as filters. By default, all
        cost allocation tags are returned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCostAllocationTags"),
            headers=[
                param[XAmzTargetListCostAllocationTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_cost_allocation_tags_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_aws_cost_explorer_service_tags_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        BillingconductorListTagsForResourceResponse, ListTagsForResourceAwsCostExplorerServiceTagsApiErrorBody
    ]:
        """A list the tags for a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) that identifies the resource to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BillingconductorListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_aws_cost_explorer_service_tags_api_error_mapper,
            request_options=request_options,
        )

    async def tag_resource2(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResource2ErrorBody]:
        """Associates the specified tags to a resource with the specified resourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to add tags.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    async def untag_resource2(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to which to delete tags.
            tag_keys: The tags to delete from the resource as a list of key-value pairs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_cost_explorer_service_operations_api("/tags/{ResourceArn}"),
            path_params=[param[str]("ResourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )
