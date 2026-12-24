# Flask CI/CD with Kubernetes and Argo CD

This repository implements a complete GitOps pipeline:

1. Pull requests and pushes run Python tests.
2. Kubernetes YAML is checked with kubeconform.
3. Docker Buildx builds the application image for pull requests or builds and pushes it for `main`.
4. Docker Hub receives immutable SHA tags and the `latest` tag.
5. GitHub Actions updates the Kubernetes deployment manifest.
6. Argo CD synchronizes the manifest automatically with the Kubernetes cluster.

## 1. Configure GitHub

Open **Settings > Secrets and variables > Actions**.

Create:

| Name | Type | Purpose |
|---|---|---|
| `DOCKERHUB_USERNAME` | Repository variable | Docker Hub account name |
| `DOCKERHUB_TOKEN` | Repository secret | Docker Hub access token |

The repository's workflow permissions must allow read/write contents. GitHub Actions also supplies `GITHUB_TOKEN` automatically; no personal token is required for updating the same repository.

## 2. Verify Kubernetes

Confirm that Kubernetes is reachable:

```powershell
kubectl config current-context
kubectl config get-contexts
kubectl get nodes
kubectl cluster-info
```

## 3. Install Argo CD

```powershell
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
kubectl get pods -n argocd
```

## 4. Create the Argo CD application

```powershell
kubectl apply -f .\argocd\application.yaml
kubectl get applications -n argocd
kubectl get pods -n flask-app
kubectl get services -n flask-app
```

## 5. Open the dashboard

```powershell
kubectl port-forward svc/argocd-server -n argocd 8080:443
```

Open `https://localhost:8080`. Retrieve the initial admin password with:

```powershell
$encodedPassword = kubectl get secret argocd-initial-admin-secret -n argocd -o jsonpath="{.data.password}"
[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($encodedPassword))
```

## 6. Deployment flow

Push a commit to `main`. GitHub Actions will test, validate, build, push `ramesh-sah/flask-cicd-deployment-kubernetes:sha-<short-sha>`, and update [kubernetes/deployment.yaml](kubernetes/deployment.yaml). Argo CD will detect the manifest commit and perform a rolling update.

Pull requests run tests and build validation but do not push an image or update Kubernetes.
