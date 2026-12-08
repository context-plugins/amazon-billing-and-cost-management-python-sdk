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
from ..errors.create_bill_scenario_error import CreateBillScenarioErrorBody, create_bill_scenario_error_mapper
from ..errors.delete_bill_scenario_error import DeleteBillScenarioErrorBody, delete_bill_scenario_error_mapper
from ..errors.get_bill_scenario_error import GetBillScenarioErrorBody, get_bill_scenario_error_mapper
from ..errors.list_bill_scenarios_error import ListBillScenariosErrorBody, list_bill_scenarios_error_mapper
from ..errors.update_bill_scenario_error import UpdateBillScenarioErrorBody, update_bill_scenario_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_bill_scenario_api import (
    XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr,
)
from ..models.enums.x_amz_target_delete_bill_scenario import XAmzTargetDeleteBillScenarioOrStr
from ..models.enums.x_amz_target_get_bill_scenario import XAmzTargetGetBillScenarioOrStr
from ..models.enums.x_amz_target_list_bill_scenarios import XAmzTargetListBillScenariosOrStr
from ..models.enums.x_amz_target_update_bill_scenario import XAmzTargetUpdateBillScenarioOrStr
from ..server.server import Server


class BillScenario:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BillScenarioWithRawResponse(client, server, auth)

    def create_bill_scenario(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new bill scenario to model potential changes to Amazon Web Services usage and costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ServiceQuotaExceededException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_bill_scenario(x_amz_target, request_options=request_options))

    def delete_bill_scenario(
        self, x_amz_target: XAmzTargetDeleteBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_bill_scenario(x_amz_target, request_options=request_options))

    def get_bill_scenario(
        self, x_amz_target: XAmzTargetGetBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of a specific bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_bill_scenario(x_amz_target, request_options=request_options))

    def list_bill_scenarios(
        self, x_amz_target: XAmzTargetListBillScenariosOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all bill scenarios for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_bill_scenarios(x_amz_target, request_options=request_options))

    def update_bill_scenario(
        self, x_amz_target: XAmzTargetUpdateBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_bill_scenario(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BillScenarioWithRawResponse:
        return self._with_raw_response


class AsyncBillScenario:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBillScenarioWithRawResponse(client, server, auth)

    async def create_bill_scenario(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new bill scenario to model potential changes to Amazon Web Services usage and costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ServiceQuotaExceededException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_bill_scenario(x_amz_target, request_options=request_options))

    async def delete_bill_scenario(
        self,
        x_amz_target: XAmzTargetDeleteBillScenarioOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_bill_scenario(x_amz_target, request_options=request_options))

    async def get_bill_scenario(
        self, x_amz_target: XAmzTargetGetBillScenarioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details of a specific bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException ResourceNotFoundException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_bill_scenario(x_amz_target, request_options=request_options))

    async def list_bill_scenarios(
        self,
        x_amz_target: XAmzTargetListBillScenariosOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all bill scenarios for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_bill_scenarios(x_amz_target, request_options=request_options))

    async def update_bill_scenario(
        self,
        x_amz_target: XAmzTargetUpdateBillScenarioOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DataUnavailableException; ValidationException ResourceNotFoundException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_bill_scenario(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBillScenarioWithRawResponse:
        return self._with_raw_response


class BillScenarioWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_bill_scenario(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBillScenarioErrorBody]:
        """Creates a new bill scenario to model potential changes to Amazon Web Services usage and costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#CreateBillScenario"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_bill_scenario_error_mapper,
            request_options=request_options,
        )

    def delete_bill_scenario(
        self, x_amz_target: XAmzTargetDeleteBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBillScenarioErrorBody]:
        """Deletes an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#DeleteBillScenario"),
            headers=[
                param[XAmzTargetDeleteBillScenarioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_bill_scenario_error_mapper,
            request_options=request_options,
        )

    def get_bill_scenario(
        self, x_amz_target: XAmzTargetGetBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillScenarioErrorBody]:
        """Retrieves details of a specific bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#GetBillScenario"),
            headers=[
                param[XAmzTargetGetBillScenarioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_bill_scenario_error_mapper,
            request_options=request_options,
        )

    def list_bill_scenarios(
        self, x_amz_target: XAmzTargetListBillScenariosOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBillScenariosErrorBody]:
        """Lists all bill scenarios for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#ListBillScenarios"),
            headers=[
                param[XAmzTargetListBillScenariosOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bill_scenarios_error_mapper,
            request_options=request_options,
        )

    def update_bill_scenario(
        self, x_amz_target: XAmzTargetUpdateBillScenarioOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateBillScenarioErrorBody]:
        """Updates an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#UpdateBillScenario"),
            headers=[
                param[XAmzTargetUpdateBillScenarioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_bill_scenario_error_mapper,
            request_options=request_options,
        )


class AsyncBillScenarioWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_bill_scenario(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBillScenarioErrorBody]:
        """Creates a new bill scenario to model potential changes to Amazon Web Services usage and costs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#CreateBillScenario"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_bill_scenario_error_mapper,
            request_options=request_options,
        )

    async def delete_bill_scenario(
        self,
        x_amz_target: XAmzTargetDeleteBillScenarioOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteBillScenarioErrorBody]:
        """Deletes an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#DeleteBillScenario"),
            headers=[
                param[XAmzTargetDeleteBillScenarioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_bill_scenario_error_mapper,
            request_options=request_options,
        )

    async def get_bill_scenario(
        self, x_amz_target: XAmzTargetGetBillScenarioOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBillScenarioErrorBody]:
        """Retrieves details of a specific bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#GetBillScenario"),
            headers=[
                param[XAmzTargetGetBillScenarioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_bill_scenario_error_mapper,
            request_options=request_options,
        )

    async def list_bill_scenarios(
        self,
        x_amz_target: XAmzTargetListBillScenariosOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBillScenariosErrorBody]:
        """Lists all bill scenarios for the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#ListBillScenarios"),
            headers=[
                param[XAmzTargetListBillScenariosOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bill_scenarios_error_mapper,
            request_options=request_options,
        )

    async def update_bill_scenario(
        self,
        x_amz_target: XAmzTargetUpdateBillScenarioOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateBillScenarioErrorBody]:
        """Updates an existing bill scenario.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_cost_explorer_service_bill_estimate_api("/#UpdateBillScenario"),
            headers=[
                param[XAmzTargetUpdateBillScenarioOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_bill_scenario_error_mapper,
            request_options=request_options,
        )
