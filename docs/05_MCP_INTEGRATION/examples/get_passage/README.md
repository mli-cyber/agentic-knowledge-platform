# Reference contract package — get_passage

**Status:** Synthetic documentation fixture, disabled; no executable tool or approved endpoint. [Developer guide](../../05.07_DEVELOPER_GUIDE.md) · [Master register](../../../MASTER_TRACEABILITY_REGISTER.md).

Files: [manifest](manifest.json), [candidate binding](binding.json), [candidate policy](policy.json). Use the single [schema bundle](../../schemas/tool_contracts.schema.json) for input, payload and normalized result fragments; use [integration records](../../schemas/integration_records.schema.json) for binding, authorization, invocation and acceptance. Do not duplicate the schemas into divergent copies. The repeated a-character digest is a synthetic shape fixture only, not an actual file digest. Endpoint and implementation refs deliberately do not resolve. This must fail execution admission.

## Developer steps

1. Select approved source/placement and pinned extraction; implement a parameterized backend lookup with current item authorization.
2. Resolve original locator; validate requested half-open span against normalized Unicode code points and exact extraction; return explicit gap when mapping missing. Do not dereference arbitrary URI or file paths.
3. Implement reviewed direct and version-specific MCP adapters over the same operation. Wire outputSchema describes the tool payload, not trusted authorization, result or acceptance records.
4. Validate [schema fixtures](../../schemas/schema_fixtures.json), including malformed arguments, missing locator, negative effect, stale result and invalid graph. Exercise real backend semantic cases (cross-placement, revoked source, invalid span, mismatched mapping) separately.
5. Resolve actual schema digest, complete dependency closure, approved endpoint, implementation revision and compatibility evidence. Run conformance and review before any enablement. Keep policy and authority independent of manifest.
6. Register candidate and exercise eligible discovery, exact binding, invocation and result acceptance. Extend with a second compatible tool/application only after applicable regression passes.

No implementation/adapters/tests directories are presented as complete; the package links to shared fixtures and the offline validator. The selected SDK, language and transport remain undecided.
