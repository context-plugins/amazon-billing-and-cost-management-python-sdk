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
from ..errors.get_recommendation_error import GetRecommendationErrorBody, get_recommendation_error_mapper
from ..errors.get_reservation_purchase_recommendation_error import (
    GetReservationPurchaseRecommendationErrorBody,
    get_reservation_purchase_recommendation_error_mapper,
)
from ..errors.get_rightsizing_recommendation_error import (
    GetRightsizingRecommendationErrorBody,
    get_rightsizing_recommendation_error_mapper,
)
from ..errors.get_savings_plans_purchase_recommendation_error import (
    GetSavingsPlansPurchaseRecommendationErrorBody,
    get_savings_plans_purchase_recommendation_error_mapper,
)
from ..errors.list_recommendations_error import ListRecommendationsErrorBody, list_recommendations_error_mapper
from ..models.enums.x_amz_target_aws_cost_explorer_service_recommendations_api import (
    XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr,
)
from ..models.enums.x_amz_target_get_reservation_purchase_recommendation import (
    XAmzTargetGetReservationPurchaseRecommendationOrStr,
)
from ..models.enums.x_amz_target_get_rightsizing_recommendation import XAmzTargetGetRightsizingRecommendationOrStr
from ..models.enums.x_amz_target_get_savings_plans_purchase_recommendation import (
    XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr,
)
from ..models.enums.x_amz_target_list_recommendations import XAmzTargetListRecommendationsOrStr
from ..server.server import Server


class Recommendations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RecommendationsWithRawResponse(client, server, auth)

    def get_recommendation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns both the current and recommended resource configuration and the estimated cost impact for a
        recommendation. The recommendationId is only valid for up to a maximum of 24 hours as recommendations are
        refreshed daily. To retrieve the recommendationId, use the ListRecommendations API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_recommendation(x_amz_target, request_options=request_options))

    def get_reservation_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetReservationPurchaseRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs.
        Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing. Amazon Web Services
        generates your recommendations by identifying your On-Demand usage during a specific time period and collecting
        your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories,
        it simulates every combination of reservations in each category of usage to identify the best number of each
        type of Reserved Instance (RI) to purchase to maximize your estimated savings. For example, Amazon Web Services
        automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon)
        Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon
        Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a
        size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This
        way, you can purchase any instance size that you want. For this example, your RI recommendation is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_reservation_purchase_recommendation(
                x_amz_target, request_options=request_options
            ),
        )

    def get_rightsizing_recommendation(
        self,
        x_amz_target: XAmzTargetGetRightsizingRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances.
        Recommendations are generated to either downsize or terminate instances, along with providing savings detail and
        metrics. For more information about calculation and function, see Optimizing Your Cost with Rightsizing
        Recommendations in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_rightsizing_recommendation(x_amz_target, request_options=request_options)
        )

    def get_savings_plans_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the Savings Plans recommendations for your account. First use
        StartSavingsPlansPurchaseRecommendationGeneration to generate a new set of recommendations, and then use
        GetSavingsPlansPurchaseRecommendation to retrieve them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_savings_plans_purchase_recommendation(
                x_amz_target, request_options=request_options
            ),
        )

    def list_recommendations(
        self, x_amz_target: XAmzTargetListRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_recommendations(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RecommendationsWithRawResponse:
        return self._with_raw_response


class AsyncRecommendations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRecommendationsWithRawResponse(client, server, auth)

    async def get_recommendation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns both the current and recommended resource configuration and the estimated cost impact for a
        recommendation. The recommendationId is only valid for up to a maximum of 24 hours as recommendations are
        refreshed daily. To retrieve the recommendationId, use the ListRecommendations API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_recommendation(x_amz_target, request_options=request_options))

    async def get_reservation_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetReservationPurchaseRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs.
        Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing. Amazon Web Services
        generates your recommendations by identifying your On-Demand usage during a specific time period and collecting
        your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories,
        it simulates every combination of reservations in each category of usage to identify the best number of each
        type of Reserved Instance (RI) to purchase to maximize your estimated savings. For example, Amazon Web Services
        automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon)
        Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon
        Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a
        size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This
        way, you can purchase any instance size that you want. For this example, your RI recommendation is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DataUnavailableException; InvalidNextTokenException; LimitExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_reservation_purchase_recommendation(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_rightsizing_recommendation(
        self,
        x_amz_target: XAmzTargetGetRightsizingRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances.
        Recommendations are generated to either downsize or terminate instances, along with providing savings detail and
        metrics. For more information about calculation and function, see Optimizing Your Cost with Rightsizing
        Recommendations in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_rightsizing_recommendation(x_amz_target, request_options=request_options)
        )

    async def get_savings_plans_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the Savings Plans recommendations for your account. First use
        StartSavingsPlansPurchaseRecommendationGeneration to generate a new set of recommendations, and then use
        GetSavingsPlansPurchaseRecommendation to retrieve them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; LimitExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_savings_plans_purchase_recommendation(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_recommendations(
        self,
        x_amz_target: XAmzTargetListRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_recommendations(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRecommendationsWithRawResponse:
        return self._with_raw_response


class RecommendationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_recommendation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRecommendationErrorBody]:
        """Returns both the current and recommended resource configuration and the estimated cost impact for a
        recommendation. The recommendationId is only valid for up to a maximum of 24 hours as recommendations are
        refreshed daily. To retrieve the recommendationId, use the ListRecommendations API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#GetRecommendation"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_recommendation_error_mapper,
            request_options=request_options,
        )

    def get_reservation_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetReservationPurchaseRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetReservationPurchaseRecommendationErrorBody]:
        """Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs.
        Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing. Amazon Web Services
        generates your recommendations by identifying your On-Demand usage during a specific time period and collecting
        your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories,
        it simulates every combination of reservations in each category of usage to identify the best number of each
        type of Reserved Instance (RI) to purchase to maximize your estimated savings. For example, Amazon Web Services
        automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon)
        Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon
        Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a
        size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This
        way, you can purchase any instance size that you want. For this example, your RI recommendation is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetReservationPurchaseRecommendation"),
            headers=[
                param[XAmzTargetGetReservationPurchaseRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_reservation_purchase_recommendation_error_mapper,
            request_options=request_options,
        )

    def get_rightsizing_recommendation(
        self,
        x_amz_target: XAmzTargetGetRightsizingRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRightsizingRecommendationErrorBody]:
        """Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances.
        Recommendations are generated to either downsize or terminate instances, along with providing savings detail and
        metrics. For more information about calculation and function, see Optimizing Your Cost with Rightsizing
        Recommendations in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRightsizingRecommendation"),
            headers=[
                param[XAmzTargetGetRightsizingRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_rightsizing_recommendation_error_mapper,
            request_options=request_options,
        )

    def get_savings_plans_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansPurchaseRecommendationErrorBody]:
        """Retrieves the Savings Plans recommendations for your account. First use
        StartSavingsPlansPurchaseRecommendationGeneration to generate a new set of recommendations, and then use
        GetSavingsPlansPurchaseRecommendation to retrieve them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansPurchaseRecommendation"),
            headers=[
                param[XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_savings_plans_purchase_recommendation_error_mapper,
            request_options=request_options,
        )

    def list_recommendations(
        self, x_amz_target: XAmzTargetListRecommendationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRecommendationsErrorBody]:
        """Returns a list of recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListRecommendations"),
            headers=[
                param[XAmzTargetListRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_recommendations_error_mapper,
            request_options=request_options,
        )


class AsyncRecommendationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_recommendation(
        self,
        x_amz_target: XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRecommendationErrorBody]:
        """Returns both the current and recommended resource configuration and the estimated cost impact for a
        recommendation. The recommendationId is only valid for up to a maximum of 24 hours as recommendations are
        refreshed daily. To retrieve the recommendationId, use the ListRecommendations API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#GetRecommendation"),
            headers=[
                param[XAmzTargetAwsCostExplorerServiceRecommendationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_recommendation_error_mapper,
            request_options=request_options,
        )

    async def get_reservation_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetReservationPurchaseRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetReservationPurchaseRecommendationErrorBody]:
        """Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs.
        Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing. Amazon Web Services
        generates your recommendations by identifying your On-Demand usage during a specific time period and collecting
        your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories,
        it simulates every combination of reservations in each category of usage to identify the best number of each
        type of Reserved Instance (RI) to purchase to maximize your estimated savings. For example, Amazon Web Services
        automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon)
        Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon
        Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a
        size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This
        way, you can purchase any instance size that you want. For this example, your RI recommendation is

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetReservationPurchaseRecommendation"),
            headers=[
                param[XAmzTargetGetReservationPurchaseRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_reservation_purchase_recommendation_error_mapper,
            request_options=request_options,
        )

    async def get_rightsizing_recommendation(
        self,
        x_amz_target: XAmzTargetGetRightsizingRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRightsizingRecommendationErrorBody]:
        """Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances.
        Recommendations are generated to either downsize or terminate instances, along with providing savings detail and
        metrics. For more information about calculation and function, see Optimizing Your Cost with Rightsizing
        Recommendations in the Billing and Cost Management User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRightsizingRecommendation"),
            headers=[
                param[XAmzTargetGetRightsizingRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_rightsizing_recommendation_error_mapper,
            request_options=request_options,
        )

    async def get_savings_plans_purchase_recommendation(
        self,
        x_amz_target: XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSavingsPlansPurchaseRecommendationErrorBody]:
        """Retrieves the Savings Plans recommendations for your account. First use
        StartSavingsPlansPurchaseRecommendationGeneration to generate a new set of recommendations, and then use
        GetSavingsPlansPurchaseRecommendation to retrieve them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSavingsPlansPurchaseRecommendation"),
            headers=[
                param[XAmzTargetGetSavingsPlansPurchaseRecommendationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_savings_plans_purchase_recommendation_error_mapper,
            request_options=request_options,
        )

    async def list_recommendations(
        self,
        x_amz_target: XAmzTargetListRecommendationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRecommendationsErrorBody]:
        """Returns a list of recommendations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.septenary("/#ListRecommendations"),
            headers=[
                param[XAmzTargetListRecommendationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_recommendations_error_mapper,
            request_options=request_options,
        )
