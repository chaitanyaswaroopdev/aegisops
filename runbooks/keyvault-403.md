# Azure Key Vault 403 Forbidden
- **Root Cause:** The Workload Identity / Managed Identity lacks RBAC permissions (`Key Vault Secrets User`) or the request is blocked by Key Vault network ACLs / Private Endpoint DNS resolution.
- **CLI Fix:**
  az role assignment create --role "Key Vault Secrets User" --assignee <identity-client-id> --scope <keyvault-resource-id>
  nslookup <vault-name>.vault.azure.net
- **YAML Patch:** Confirm the `ServiceAccount` annotation `azure.workload.identity/client-id` matches the assigned identity.
