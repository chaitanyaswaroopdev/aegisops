variable "resource_group_name" {
  description = "Azure Resource Group for AegisOps"
  type        = string
  default     = "rg-aegisops-dev"
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "eastus"
}

variable "backend_image" {
  description = "Public Docker Hub image for the AegisOps FastAPI backend"
  type        = string
  default     = "ghcr.io/chaitanyaswaroopdev/aegisops-backend:latest"
}

variable "frontend_image" {
  description = "Public Docker Hub image for the AegisOps frontend"
  type        = string
  default     = "ghcr.io/chaitanyaswaroopdev/aegisops-frontend:latest"
}
