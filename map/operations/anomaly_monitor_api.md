<!-- Generated file — do not edit; regenerated with the SDK. -->

# AnomalyMonitorApi — operations

Accessor: `client.anomaly_monitor_api` · Source: `amazon_billing_and_cost_management/apis/anomaly_monitor_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.anomaly_monitor_api.create_anomaly_monitor2

- **Route**: `POST /#CreateAnomalyMonitor`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_anomaly_monitor2(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAnomalyMonitor2ErrorBody]`
- **Error**: `CreateAnomalyMonitor2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target.py` |
| `CreateAnomalyMonitor2ErrorBody` | `amazon_billing_and_cost_management/errors/create_anomaly_monitor2_error.py` |

### client.anomaly_monitor_api.delete_anomaly_monitor

- **Route**: `POST /#DeleteAnomalyMonitor`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_anomaly_monitor(x_amz_target: XAmzTargetDeleteAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAnomalyMonitorErrorBody]`
- **Error**: `DeleteAnomalyMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAnomalyMonitorOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_delete_anomaly_monitor.py` |
| `DeleteAnomalyMonitorErrorBody` | `amazon_billing_and_cost_management/errors/delete_anomaly_monitor_error.py` |

### client.anomaly_monitor_api.get_anomaly_monitors

- **Route**: `POST /#GetAnomalyMonitors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_anomaly_monitors(x_amz_target: XAmzTargetGetAnomalyMonitorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAnomalyMonitorsErrorBody]`
- **Error**: `GetAnomalyMonitorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAnomalyMonitorsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_get_anomaly_monitors.py` |
| `GetAnomalyMonitorsErrorBody` | `amazon_billing_and_cost_management/errors/get_anomaly_monitors_error.py` |

### client.anomaly_monitor_api.update_anomaly_monitor

- **Route**: `POST /#UpdateAnomalyMonitor`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_anomaly_monitor(x_amz_target: XAmzTargetUpdateAnomalyMonitorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAnomalyMonitorErrorBody]`
- **Error**: `UpdateAnomalyMonitorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAnomalyMonitorOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_update_anomaly_monitor.py` |
| `UpdateAnomalyMonitorErrorBody` | `amazon_billing_and_cost_management/errors/update_anomaly_monitor_error.py` |

