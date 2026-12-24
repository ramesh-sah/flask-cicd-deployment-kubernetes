# Flask CI/CD with Kubernetes and Argo CD

This repository builds and tests the Flask application, publishes a Docker image to Docker Hub, updates the Kubernetes manifest with the commit SHA, and allows Argo CD to deploy it.

## GitHub Actions configuration

Create these repository settings:

- Variable `DOCKERHUB_USERNAME`: your Docker Hub username
- Secret `DOCKERHUB_TOKEN`: a Docker Hub access token

The workflow uses `ramesh-sah` by default if `DOCKERHUB_USERNAME` is not set.

## Install Argo CD

Confirm that Kubernetes is reachable:

```powershell
kubectl config current-context
kubectl config get-contexts
kubectl get nodes
kubectl cluster-info
```

Install Argo CD:

```powershell
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl get pods -n argocd
```

Create the Argo CD application:

```powershell
kubectl apply -f .\argocd\application.yaml
kubectl get applications -n argocd
kubectl get pods -n flask-app
kubectl get services -n flask-app
```

For a local dashboard:

```powershell
kubectl port-forward svc/argocd-server -n argocd 8080:443
```

Open `https://localhost:8080`. Retrieve the initial admin password with:

```powershell
$encodedPassword = kubectl get secret argocd-initial-admin-secret -n argocd -o jsonpath="{.data.password}"
[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($encodedPassword))
```
