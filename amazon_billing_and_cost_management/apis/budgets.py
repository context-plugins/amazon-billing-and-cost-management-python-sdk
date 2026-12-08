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
from ..errors.create_budget_error import CreateBudgetErrorBody, create_budget_error_mapper
from ..errors.delete_budget_error import DeleteBudgetErrorBody, delete_budget_error_mapper
from ..errors.describe_budget_error import DescribeBudgetErrorBody, describe_budget_error_mapper
from ..errors.describe_budgets_error import DescribeBudgetsErrorBody, describe_budgets_error_mapper
from ..errors.update_budget_error import UpdateBudgetErrorBody, update_budget_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_budgets_api import (
    XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr,
)
from ..models.enums.x_amz_target_delete_budget import XAmzTargetDeleteBudgetOrStr
from ..models.enums.x_amz_target_describe_budget import XAmzTargetDescribeBudgetOrStr
from ..models.enums.x_amz_target_describe_budgets import XAmzTargetDescribeBudgetsOrStr
from ..models.enums.x_amz_target_update_budget import XAmzTargetUpdateBudgetOrStr
from ..server.server import Server


class Budgets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BudgetsWithRawResponse(client, server, auth)

    def create_budget(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a budget and, if included, notifications and subscribers. Only one of BudgetLimit or
        PlannedBudgetLimits can be present in the syntax at one time. Use the syntax that matches your use case. The
        Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section.
        Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either
        FilterExpression and Metrics or CostFilters and CostTypes, not both or a different combination. We recommend
        using FilterExpression and Metrics as they provide more flexible and powerful filtering capabilities. The
        Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; InvalidParameterException;
                ThrottlingException CreationLimitExceededException DuplicateRecordException InternalErrorException
                NotFoundException ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_budget(x_amz_target, request_options=request_options))

    def delete_budget(
        self, x_amz_target: XAmzTargetDeleteBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a budget. You can delete your budget at any time. Deleting a budget also deletes the notifications
        and subscribers that are associated with that budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_budget(x_amz_target, request_options=request_options))

    def describe_budget(
        self, x_amz_target: XAmzTargetDescribeBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a budget. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the
        Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_budget(x_amz_target, request_options=request_options))

    def describe_budgets(
        self, x_amz_target: XAmzTargetDescribeBudgetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the budgets that are associated with an account. The Request Syntax section shows the BudgetLimit
        syntax. For PlannedBudgetLimits, see the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; ThrottlingException InternalErrorException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_budgets(x_amz_target, request_options=request_options))

    def update_budget(
        self, x_amz_target: XAmzTargetUpdateBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a budget. You can change every part of a budget except for the budgetName and the calculatedSpend.
        When you modify a budget, the calculatedSpend drops to zero until Amazon Web Services has new usage data to use
        for forecasting. Only one of BudgetLimit or PlannedBudgetLimits can be present in the syntax at one time. Use
        the syntax that matches your case. The Request Syntax section shows the BudgetLimit syntax. For
        PlannedBudgetLimits, see the Examples section. Similarly, only one set of filter and metric selections can be
        present in the syntax at one time. Either FilterExpression and Metrics or CostFilters and CostTypes, not both or
        a different combination. We recommend using FilterExpression and Metrics as they provide more flexible and
        powerful filtering capabilities. The Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; InvalidParameterException;
                ThrottlingException InternalErrorException NotFoundException ServiceQuotaExceededException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_budget(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BudgetsWithRawResponse:
        return self._with_raw_response


class AsyncBudgets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBudgetsWithRawResponse(client, server, auth)

    async def create_budget(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a budget and, if included, notifications and subscribers. Only one of BudgetLimit or
        PlannedBudgetLimits can be present in the syntax at one time. Use the syntax that matches your use case. The
        Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section.
        Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either
        FilterExpression and Metrics or CostFilters and CostTypes, not both or a different combination. We recommend
        using FilterExpression and Metrics as they provide more flexible and powerful filtering capabilities. The
        Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; InvalidParameterException;
                ThrottlingException CreationLimitExceededException DuplicateRecordException InternalErrorException
                NotFoundException ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_budget(x_amz_target, request_options=request_options))

    async def delete_budget(
        self, x_amz_target: XAmzTargetDeleteBudgetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a budget. You can delete your budget at any time. Deleting a budget also deletes the notifications
        and subscribers that are associated with that budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_budget(x_amz_target, request_options=request_options))

    async def describe_budget(
        self, x_amz_target: XAmzTargetDescribeBudgetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes a budget. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the
        Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalErrorException InvalidParameterException; ThrottlingException
                NotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_budget(x_amz_target, request_options=request_options))

    async def describe_budgets(
        self, x_amz_target: XAmzTargetDescribeBudgetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the budgets that are associated with an account. The Request Syntax section shows the BudgetLimit
        syntax. For PlannedBudgetLimits, see the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ExpiredNextTokenException; InvalidNextTokenException;
                InvalidParameterException; ThrottlingException InternalErrorException NotFoundException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_budgets(x_amz_target, request_options=request_options))

    async def update_budget(
        self, x_amz_target: XAmzTargetUpdateBudgetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a budget. You can change every part of a budget except for the budgetName and the calculatedSpend.
        When you modify a budget, the calculatedSpend drops to zero until Amazon Web Services has new usage data to use
        for forecasting. Only one of BudgetLimit or PlannedBudgetLimits can be present in the syntax at one time. Use
        the syntax that matches your case. The Request Syntax section shows the BudgetLimit syntax. For
        PlannedBudgetLimits, see the Examples section. Similarly, only one set of filter and metric selections can be
        present in the syntax at one time. Either FilterExpression and Metrics or CostFilters and CostTypes, not both or
        a different combination. We recommend using FilterExpression and Metrics as they provide more flexible and
        powerful filtering capabilities. The Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BillingViewHealthStatusException; InvalidParameterException;
                ThrottlingException InternalErrorException NotFoundException ServiceQuotaExceededException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_budget(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBudgetsWithRawResponse:
        return self._with_raw_response


class BudgetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_budget(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBudgetErrorBody]:
        """Creates a budget and, if included, notifications and subscribers. Only one of BudgetLimit or
        PlannedBudgetLimits can be present in the syntax at one time. Use the syntax that matches your use case. The
        Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section.
        Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either
        FilterExpression and Metrics or CostFilters and CostTypes, not both or a different combination. We recommend
        using FilterExpression and Metrics as they provide more flexible and powerful filtering capabilities. The
        Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateBudget"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_budget_error_mapper,
            request_options=request_options,
        )

    def delete_budget(
        self, x_amz_target: XAmzTargetDeleteBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBudgetErrorBody]:
        """Deletes a budget. You can delete your budget at any time. Deleting a budget also deletes the notifications
        and subscribers that are associated with that budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteBudget"),
            headers=[
                param[XAmzTargetDeleteBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_budget_error_mapper,
            request_options=request_options,
        )

    def describe_budget(
        self, x_amz_target: XAmzTargetDescribeBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBudgetErrorBody]:
        """Describes a budget. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the
        Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DescribeBudget"),
            headers=[
                param[XAmzTargetDescribeBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budget_error_mapper,
            request_options=request_options,
        )

    def describe_budgets(
        self, x_amz_target: XAmzTargetDescribeBudgetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBudgetsErrorBody]:
        """Lists the budgets that are associated with an account. The Request Syntax section shows the BudgetLimit
        syntax. For PlannedBudgetLimits, see the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DescribeBudgets"),
            headers=[
                param[XAmzTargetDescribeBudgetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_budgets_error_mapper,
            request_options=request_options,
        )

    def update_budget(
        self, x_amz_target: XAmzTargetUpdateBudgetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBudgetErrorBody]:
        """Updates a budget. You can change every part of a budget except for the budgetName and the calculatedSpend.
        When you modify a budget, the calculatedSpend drops to zero until Amazon Web Services has new usage data to use
        for forecasting. Only one of BudgetLimit or PlannedBudgetLimits can be present in the syntax at one time. Use
        the syntax that matches your case. The Request Syntax section shows the BudgetLimit syntax. For
        PlannedBudgetLimits, see the Examples section. Similarly, only one set of filter and metric selections can be
        present in the syntax at one time. Either FilterExpression and Metrics or CostFilters and CostTypes, not both or
        a different combination. We recommend using FilterExpression and Metrics as they provide more flexible and
        powerful filtering capabilities. The Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateBudget"),
            headers=[
                param[XAmzTargetUpdateBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_budget_error_mapper,
            request_options=request_options,
        )


class AsyncBudgetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_budget(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBudgetErrorBody]:
        """Creates a budget and, if included, notifications and subscribers. Only one of BudgetLimit or
        PlannedBudgetLimits can be present in the syntax at one time. Use the syntax that matches your use case. The
        Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the Examples section.
        Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either
        FilterExpression and Metrics or CostFilters and CostTypes, not both or a different combination. We recommend
        using FilterExpression and Metrics as they provide more flexible and powerful filtering capabilities. The
        Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#CreateBudget"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBudgetsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_budget_error_mapper,
            request_options=request_options,
        )

    async def delete_budget(
        self, x_amz_target: XAmzTargetDeleteBudgetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBudgetErrorBody]:
        """Deletes a budget. You can delete your budget at any time. Deleting a budget also deletes the notifications
        and subscribers that are associated with that budget.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DeleteBudget"),
            headers=[
                param[XAmzTargetDeleteBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_budget_error_mapper,
            request_options=request_options,
        )

    async def describe_budget(
        self, x_amz_target: XAmzTargetDescribeBudgetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBudgetErrorBody]:
        """Describes a budget. The Request Syntax section shows the BudgetLimit syntax. For PlannedBudgetLimits, see the
        Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DescribeBudget"),
            headers=[
                param[XAmzTargetDescribeBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budget_error_mapper,
            request_options=request_options,
        )

    async def describe_budgets(
        self, x_amz_target: XAmzTargetDescribeBudgetsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeBudgetsErrorBody]:
        """Lists the budgets that are associated with an account. The Request Syntax section shows the BudgetLimit
        syntax. For PlannedBudgetLimits, see the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#DescribeBudgets"),
            headers=[
                param[XAmzTargetDescribeBudgetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_budgets_error_mapper,
            request_options=request_options,
        )

    async def update_budget(
        self, x_amz_target: XAmzTargetUpdateBudgetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBudgetErrorBody]:
        """Updates a budget. You can change every part of a budget except for the budgetName and the calculatedSpend.
        When you modify a budget, the calculatedSpend drops to zero until Amazon Web Services has new usage data to use
        for forecasting. Only one of BudgetLimit or PlannedBudgetLimits can be present in the syntax at one time. Use
        the syntax that matches your case. The Request Syntax section shows the BudgetLimit syntax. For
        PlannedBudgetLimits, see the Examples section. Similarly, only one set of filter and metric selections can be
        present in the syntax at one time. Either FilterExpression and Metrics or CostFilters and CostTypes, not both or
        a different combination. We recommend using FilterExpression and Metrics as they provide more flexible and
        powerful filtering capabilities. The Request Syntax section shows the FilterExpression/Metrics syntax.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_budget_actions_api("/#UpdateBudget"),
            headers=[
                param[XAmzTargetUpdateBudgetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_budget_error_mapper,
            request_options=request_options,
        )
