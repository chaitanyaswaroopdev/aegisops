output "backend_url" {
  description = "Public URL for the AegisOps backend API"
  value       = "https://${azurerm_container_app.backend.ingress[0].fqdn}"
}

output "frontend_url" {
  description = "Public URL for the AegisOps frontend dashboard"
  value       = "https://${azurerm_container_app.frontend.ingress[0].fqdn}"
}
