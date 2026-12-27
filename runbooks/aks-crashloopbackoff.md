# AKS CrashLoopBackOff
- **Root Cause:** The container starts and immediately exits (OOMKilled, missing env var, or failing liveness/readiness probe).
- **CLI Fix:**
  kubectl logs <pod-name> -n <namespace> --previous
  kubectl describe pod <pod-name> -n <namespace> | grep -A 5 "Last State"
- **YAML Patch:** Increase `resources.limits.memory` or fix the failing `livenessProbe.httpGet.path`.
