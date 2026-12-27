# Private AKS / VNet DNS & Connectivity Timeout
- **Root Cause:** Private endpoint DNS resolution failed, or VNet peering / route table / NSG is blocking outbound traffic to port 443.
- **CLI Fix:**
  nslookup <private-endpoint-fqdn>
  az network private-dns zone list -g <resource-group> -o table
  az network nsg rule list --nsg-name <nsg-name> -g <resource-group> -o table
- **YAML / Config Patch:** Verify the private DNS zone link is attached to your AKS VNet and allow outbound TCP 443 in the subnet NSG.
