# NSG Blocked Port / Connection Timed Out
- **Root Cause:** An Azure Network Security Group (NSG) rule on the subnet or NIC is denying inbound/outbound traffic on the required application port (e.g., 443, 8080, or 5432).
- **CLI Fix:**
  az network nsg rule list -g <rg-name> --nsg-name <nsg-name> -o table
  az network watcher test-ip-flow --direction Inbound --local 10.0.1.4:8080 --remote 0.0.0.0:12345 --protocol TCP --vm <vm-name> -g <rg-name>
- **YAML Patch:** Add an explicit `Allow` inbound rule in Terraform or Bicep with a higher priority (lower number) than `DenyAllInBound`.
