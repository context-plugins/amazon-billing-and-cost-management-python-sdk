<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReportDefinitionApi — operations

Accessor: `client.report_definition_api` · Source: `amazon_billing_and_cost_management/apis/report_definition_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.report_definition_api.delete_report_definition

- **Route**: `POST /#DeleteReportDefinition`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_report_definition_api`
- **Signature**: `def delete_report_definition(x_amz_target: XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteReportDefinitionErrorBody]`
- **Error**: `DeleteReportDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCostExplorerServiceReportDefinitionApiOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_aws_cost_explorer_service_report_definition_api.py` |
| `DeleteReportDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/delete_report_definition_error.py` |

### client.report_definition_api.describe_report_definitions

- **Route**: `POST /#DescribeReportDefinitions`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_report_definition_api`
- **Signature**: `def describe_report_definitions(x_amz_target: XAmzTargetDescribeReportDefinitionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReportDefinitionsErrorBody]`
- **Error**: `DescribeReportDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReportDefinitionsOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_describe_report_definitions.py` |
| `DescribeReportDefinitionsErrorBody` | `amazon_billing_and_cost_management/errors/describe_report_definitions_error.py` |

### client.report_definition_api.modify_report_definition

- **Route**: `POST /#ModifyReportDefinition`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_report_definition_api`
- **Signature**: `def modify_report_definition(x_amz_target: XAmzTargetModifyReportDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyReportDefinitionErrorBody]`
- **Error**: `ModifyReportDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyReportDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_modify_report_definition.py` |
| `ModifyReportDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/modify_report_definition_error.py` |

### client.report_definition_api.put_report_definition

- **Route**: `POST /#PutReportDefinition`
- **Auth**: `sigv4`
- **Server**: `default_aws_cost_explorer_service_report_definition_api`
- **Signature**: `def put_report_definition(x_amz_target: XAmzTargetPutReportDefinitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutReportDefinitionErrorBody]`
- **Error**: `PutReportDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutReportDefinitionOrStr` | `amazon_billing_and_cost_management/models/enums/x_amz_target_put_report_definition.py` |
| `PutReportDefinitionErrorBody` | `amazon_billing_and_cost_management/errors/put_report_definition_error.py` |

