<!-- Generated file — do not edit; regenerated with the SDK. -->

# Forecasting — operations

Accessor: `client.forecasting` · Source: `amazon_billing_and_cost_management/apis/forecasting.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.forecasting.get_cost_forecast

- **Route**: `POST /#GetCostForecast`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cost_forecast(x_amz_target: XAmzTargetAwsCostExplorerServiceForecastingApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCostForecastErrorBody]`
- **Error**: `GetCostForecastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceForecastingApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_forecasting_api.py` |
| `GetCostForecastErrorBody` | `amazon_billing_and_cost_management/errors/get_cost_forecast_error.py` |

### client.forecasting.get_usage_forecast

- **Route**: `POST /#GetUsageForecast`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_usage_forecast(x_amz_target: XAmzTargetGetUsageForecastOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUsageForecastErrorBody]`
- **Error**: `GetUsageForecastErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUsageForecastOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_usage_forecast.py` |
| `GetUsageForecastErrorBody` | `amazon_billing_and_cost_management/errors/get_usage_forecast_error.py` |

