# Terraform Error Acquiring the State Lock
- **Root Cause:** A previous `terraform apply` or CI/CD pipeline run crashed or was interrupted, leaving an active lease lock on the Azure Blob Storage state backend.
- **CLI Fix:**
  terraform force-unlock -force <LOCK_ID>
  # Verify no active GitHub Actions / Azure DevOps run is touching state before unlocking
- **YAML Patch:** Add `concurrency:` cancellation guards to your GitHub Actions workflow to prevent parallel runs.
