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
from ..errors.create_budget_action_error import CreateBudgetActionErrorBody, create_budget_action_error_mapper
from ..errors.delete_budget_action_error import DeleteBudgetActionErrorBody, delete_budget_action_error_mapper
from ..errors.describe_budget_action_error import DescribeBudgetActionErrorBody, describe_budget_action_error_mapper
from ..errors.describe_budget_actions_for_account_error import (
    DescribeBudgetActionsForAccountErrorBody,
    describe_budget_actions_for_account_error_mapper,
)
from ..errors.describe_budget_actions_for_budget_error import (
    DescribeBudgetActionsForBudgetErrorBody,
    describe_budget_actions_for_budget_error_mapper,
)
from ..errors.execute_budget_action_error import ExecuteBudgetActionErrorBody, execute_budget_action_error_mapper
from ..errors.update_budget_action_error import UpdateBudgetActionErrorBody, update_budget_action_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_budget_actions_api import (
    XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr,
)
from ..models.enums.x_amz_target_delete_budget_action import XAmzTargetDeleteBudgetActionOrStr
from ..models.enums.x_amz_target_describe_budget_action import XAmzTargetDescribeBudgetActionOrStr
from ..models.enums.x_amz_target_describe_budget_actions_for_account import (
    XAmzTargetDescribeBudgetActionsForAccountOrStr,
)
from ..models.enums.x_amz_target_describe_budget_actions_for_budget import XAmzTargetDescribeBudgetActionsForBudgetOrStr
from ..models.enums.x_amz_target_execute_budget_action import XAmzTargetExecuteBudgetActionOrStr
from ..models.enums.x_amz_target_update_budget_action import XAmzTargetUpdateBudgetActionOrStr
from ..server.server import Server


class BudgetActions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BudgetActionsWithRawResponse(client, server, auth)

    def create_budget_action(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException CreationLimitExceededException DuplicateRecordException
                InternalErrorException InvalidParameterException; ThrottlingException NotFoundException
                ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_budget_action(x_amz_target, request_options=request_options))

    def delete_budget_action(
        self, x_amz_target: XAmzTargetDeleteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ResourceLockedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_budget_action(x_amz_target, request_options=request_options))

    def describe_budget_action(
        self, x_amz_target: XAmzTargetDescribeBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a budget action detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_budget_action(x_amz_target, request_options=request_options))

    def describe_budget_actions_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all of the budget actions for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidNextTokenException; InvalidParameterException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_budget_actions_for_account(x_amz_target, request_options=request_options)
        )

    def describe_budget_actions_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForBudgetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all of the budget actions for a budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidNextTokenException; InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_budget_actions_for_budget(x_amz_target, request_options=request_options)
        )

    def execute_budget_action(
        self, x_amz_target: XAmzTargetExecuteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Executes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ResourceLockedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.execute_budget_action(x_amz_target, request_options=request_options))

    def update_budget_action(
        self, x_amz_target: XAmzTargetUpdateBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ResourceLockedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_budget_action(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BudgetActionsWithRawResponse:
        return self._with_raw_response


class AsyncBudgetActions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBudgetActionsWithRawResponse(client, server, auth)

    async def create_budget_action(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException CreationLimitExceededException DuplicateRecordException
                InternalErrorException InvalidParameterException; ThrottlingException NotFoundException
                ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_budget_action(x_amz_target, request_options=request_options))

    async def delete_budget_action(
        self,
        x_amz_target: XAmzTargetDeleteBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ResourceLockedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_budget_action(x_amz_target, request_options=request_options))

    async def describe_budget_action(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a budget action detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_budget_action(x_amz_target, request_options=request_options)
        )

    async def describe_budget_actions_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all of the budget actions for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidNextTokenException; InvalidParameterException;
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_budget_actions_for_account(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_budget_actions_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForBudgetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes all of the budget actions for a budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidNextTokenException; InvalidParameterException;
                ThrottlingException NotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_budget_actions_for_budget(
                x_amz_target, request_options=request_options
            ),
        )

    async def execute_budget_action(
        self,
        x_amz_target: XAmzTargetExecuteBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Executes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ResourceLockedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.execute_budget_action(x_amz_target, request_options=request_options)
        )

    async def update_budget_action(
        self,
        x_amz_target: XAmzTargetUpdateBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ResourceLockedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_budget_action(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBudgetActionsWithRawResponse:
        return self._with_raw_response


class BudgetActionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_budget_action(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBudgetActionErrorBody]:
        """Creates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateBudgetAction"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_budget_action_error_mapper,
            request_options=request_options,
        )

    def delete_budget_action(
        self, x_amz_target: XAmzTargetDeleteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBudgetActionErrorBody]:
        """Deletes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteBudgetAction"),
            headers=[
                param[XAmzTargetDeleteBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_budget_action_error_mapper,
            request_options=request_options,
        )

    def describe_budget_action(
        self, x_amz_target: XAmzTargetDescribeBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBudgetActionErrorBody]:
        """Describes a budget action detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DescribeBudgetAction"),
            headers=[
                param[XAmzTargetDescribeBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_action_error_mapper,
            request_options=request_options,
        )

    def describe_budget_actions_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionsForAccountErrorBody]:
        """Describes all of the budget actions for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetActionsForAccount"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetActionsForAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_actions_for_account_error_mapper,
            request_options=request_options,
        )

    def describe_budget_actions_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForBudgetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionsForBudgetErrorBody]:
        """Describes all of the budget actions for a budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetActionsForBudget"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetActionsForBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_actions_for_budget_error_mapper,
            request_options=request_options,
        )

    def execute_budget_action(
        self, x_amz_target: XAmzTargetExecuteBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ExecuteBudgetActionErrorBody]:
        """Executes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#ExecuteBudgetAction"),
            headers=[
                param[XAmzTargetExecuteBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=execute_budget_action_error_mapper,
            request_options=request_options,
        )

    def update_budget_action(
        self, x_amz_target: XAmzTargetUpdateBudgetActionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBudgetActionErrorBody]:
        """Updates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateBudgetAction"),
            headers=[
                param[XAmzTargetUpdateBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_budget_action_error_mapper,
            request_options=request_options,
        )


class AsyncBudgetActionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_budget_action(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBudgetActionErrorBody]:
        """Creates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateBudgetAction"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBudgetActionsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_budget_action_error_mapper,
            request_options=request_options,
        )

    async def delete_budget_action(
        self,
        x_amz_target: XAmzTargetDeleteBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBudgetActionErrorBody]:
        """Deletes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteBudgetAction"),
            headers=[
                param[XAmzTargetDeleteBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_budget_action_error_mapper,
            request_options=request_options,
        )

    async def describe_budget_action(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionErrorBody]:
        """Describes a budget action detail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DescribeBudgetAction"),
            headers=[
                param[XAmzTargetDescribeBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_action_error_mapper,
            request_options=request_options,
        )

    async def describe_budget_actions_for_account(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionsForAccountErrorBody]:
        """Describes all of the budget actions for an account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetActionsForAccount"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetActionsForAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_actions_for_account_error_mapper,
            request_options=request_options,
        )

    async def describe_budget_actions_for_budget(
        self,
        x_amz_target: XAmzTargetDescribeBudgetActionsForBudgetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeBudgetActionsForBudgetErrorBody]:
        """Describes all of the budget actions for a budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api(
                "/#DescribeBudgetActionsForBudget"
            ),
            headers=[
                param[XAmzTargetDescribeBudgetActionsForBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_actions_for_budget_error_mapper,
            request_options=request_options,
        )

    async def execute_budget_action(
        self,
        x_amz_target: XAmzTargetExecuteBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ExecuteBudgetActionErrorBody]:
        """Executes a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#ExecuteBudgetAction"),
            headers=[
                param[XAmzTargetExecuteBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=execute_budget_action_error_mapper,
            request_options=request_options,
        )

    async def update_budget_action(
        self,
        x_amz_target: XAmzTargetUpdateBudgetActionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBudgetActionErrorBody]:
        """Updates a budget action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateBudgetAction"),
            headers=[
                param[XAmzTargetUpdateBudgetActionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_budget_action_error_mapper,
            request_options=request_options,
        )
