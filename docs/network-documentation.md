# Network Documentation

**Scope:** Functional requirements, validation, user interface, execution behavior, and acceptance criteria for Network Documentation.
**Excludes:** General product requirements, shared technical architecture, and execution history.

## Functional requirements

### Prefix

- Support IPv4 and IPv6 with explicit prefix lengths.
- Reject CIDRs containing host bits.
- Support all applicable native scopes, including no scope.
- Do not automatically expand scopes to descendants.
- Support existing VRFs and all applicable native attributes.
- Dynamically support applicable custom fields and native validation.

### Duplicate handling

- Same CIDR and VRF, regardless of scope: warning and acknowledgement.
- Same CIDR in another VRF: information only.
- Native uniqueness violation: block creation.
- Do not display parent or child prefix information.
- Do not automatically reuse existing prefixes in ordinary creation.
- Do not disclose inaccessible objects.

### VLAN

- Optional association.
- Find or create by VLAN ID within the selected VLAN Group.
- Reuse compatible existing VLANs without modification.
- Suggest Prefix Role, Tenant, and Status for new VLANs where applicable and valid.
- Allow independent editing of suggested values.
- Select tags independently.
- Enter names and descriptions manually.
- Handle custom fields independently for each object.

### VLAN Group

- Discover groups within the exact selected scope.
- Require manual selection, even when only one group exists.
- Offer explicit creation when no suitable group exists.
- Inherit the selected scope for new groups.
- Support applicable native attributes and validation.

## Additional validation requirements

- Respect native prefix length restrictions, including rejection of /0.
- Support /32 and /128 where permitted by native validation.
- Block ambiguous or incompatible VLAN reuse.
- Validate custom-field requirements, defaults, uniqueness,
  visibility, editability, and related-object permissions.
- Respect native custom validators.
- Never create custom-field definitions automatically.

## User interface requirements

- Reuse suitable native NetBox components throughout the workflow.
- Introduce custom components only when a native gap is demonstrated.
- Preserve entered values during dynamic form updates.
- Display validation errors using native field-level feedback.
- Update VLAN Group choices automatically when the scope changes.
- Filter VLAN choices by the selected VLAN Group.
- Display VLAN descriptions beneath their names.
- Preserve native VLAN Group defaults, including VID ranges.
- Maintain viewport stability during form updates.
- Use responsive cards and vertically aligned field labels.
- Keep optional Prefix Custom Fields and Additional Information
  collapsible, preserving their state during preview and editing.
- Automatically expand sections containing required fields or
  validation errors.
- Keep new VLAN and VLAN Group fields visible while creation is selected.
- Navigate to the first visible invalid field after failed validation.
- Present successful previews in a separate Confirmation Summary view.
- Group confirmation values by object and functional context.
- Clearly identify new objects and their intended associations.
- Display informational messages and warnings in the summary.
- Disable the creation action until applicable warnings are acknowledged.
- Allow users to return to editing without losing entered values.
- Reset the workflow and viewport on browser reload after preview.
- Clearly communicate validation outcomes and subsequent actions.
- Identify all created and reused objects in operation feedback.
- Follow the feedback classification defined in [product.md](product.md).

## Confirmation and execution

- Require applicable native permissions for preview and execution.
- Allow Prefix creation independently of VLAN and VLAN Group creation permissions.
- Allow compatible existing VLAN and VLAN Group selection with native view permissions.
- Do not require add or change permissions to reuse existing objects.
- Disable new VLAN and VLAN Group creation controls when the corresponding
  native add permission is absent.
- Enforce conditional object creation permissions during transactional persistence.
- A successful preview does not guarantee final creation authorization.
- Provide a preview without persistent side effects.
- Require explicit creation confirmation through the Create Objects action.
- Do not require a separate confirmation-validation action in the UI.
- Preserve mandatory server-side revalidation before creation.
- Bind confirmation to validated inputs, user identity, and session.
- Invalidate confirmation when relevant inputs or validation results change.
- Require fresh acknowledgement of current warnings.
- Reject invalid, expired, or tampered confirmation tokens.
- Prevent unintended execution replay.
- Preserve intentional duplicate creation where native rules permit.
- Revalidate permissions, constraints, and object availability before execution.
- Execute related object creation atomically.
- Preserve existing objects and native audit records.
- Do not require instance-specific configuration or NetBox core modifications.
- Follow the authorization and persistence requirements in [architecture.md](architecture.md).

## Acceptance criteria

- ND-AC-001: Native UI, authentication, authorization, and restricted object selection.
- ND-AC-002: IPv4/IPv6 validation, native attributes, scopes, and approved duplicate handling.
- ND-AC-003: Optional VLAN association, non-destructive reuse, and integrated VLAN and VLAN Group creation.
- ND-AC-004: Independent native custom-field handling and validation.
- ND-AC-005: Side-effect-free preview, confirmation, revalidation, replay protection, concurrency safety, atomicity, rollback, and native auditing.
- ND-AC-006: Runtime compatibility, applicable technical validation, and documented recovery.
- ND-AC-007: Documentation, reviewed integration, and issue reconciliation.