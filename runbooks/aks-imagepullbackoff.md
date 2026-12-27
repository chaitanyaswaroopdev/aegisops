# AKS ImagePullBackOff / ErrImagePull
- **Root Cause:** The AKS kubelet cannot pull the container image from Azure Container Registry (ACR) or Docker Hub due to missing `AcrPull` role assignment, expired credentials, or an invalid image tag.
- **CLI Fix:**
  az aks update -n <aks-name> -g <rg-name> --attach-acr <acr-name>
  kubectl describe pod <pod-name> -n <namespace>
- **YAML Patch:** Verify `spec.containers[].image` tag exists and add `imagePullSecrets` if using a private registry.
