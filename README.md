# DevOps Playground

This repository is a small hands-on playground for practicing modern DevOps workflows end to end:

- Build a container image
- Run the app locally with Docker Compose
- Deploy to Kubernetes
- Sync deployments with Argo CD
- Run CI with GitHub Actions
- Scan code with SonarQube and CodeQL

You can practice most of it fully locally on your laptop without renting a server.

## What We Are Building

The demo app is a tiny Python service that serves city data over HTTP.

Endpoints:

- `GET /healthz`
- `GET /readyz`
- `GET /api/cities`
- `GET /api/cities/{slug}`
- `POST /api/cities`

This is intentionally simple so you can focus on the tooling.

## Repository Layout

- `app/` application code
- `tests/` unit tests
- `.github/workflows/` CI and scanning
- `k8s/` Kubernetes manifests
- `argocd/` Argo CD application manifest

## Run Locally

### Python

```bash
python3 -m unittest discover -s tests
python3 app/server.py
```

Open `http://localhost:8000/api/cities`.

### Docker

```bash
docker build -t devops-playground:local .
docker run --rm -p 8000:8000 devops-playground:local
```

### Docker Compose

```bash
docker compose up --build
```

## 100% Local DevOps Lab

You can learn the workflow in four layers on one machine:

1. App and tests with Python
2. Image build and local runtime with Docker
3. Code scanning with local SonarQube in Docker
4. Kubernetes and Argo CD with a local cluster such as `kind` or `minikube`

### Local stack with Docker

This repo includes a dedicated local lab compose file that starts:

- The app on `http://localhost:8000`
- SonarQube on `http://localhost:9000`

Run it with:

```bash
make devops-up
```

Stop it with:

```bash
make devops-down
```

### Local SonarQube workflow

1. Start the local stack with `make devops-up`
2. Open `http://localhost:9000`
3. Finish SonarQube first-time setup and create a token
4. Run a scan from your machine or CI using that token

If you later want local CLI scanning, install `sonar-scanner` and point it at:

- Host URL: `http://localhost:9000`
- Project config: [sonar-project.properties](/Users/abdulsattar/Desktop/Adnan/github%20mcp%20server/sonar-project.properties:1)

### Local Kubernetes with kind

Install `kind` and create a cluster:

```bash
kind create cluster --name devops-playground
```

Build the image and load it into the cluster:

```bash
docker build -t devops-playground:local .
kind load docker-image devops-playground:local --name devops-playground
```

Deploy the local manifest:

```bash
make k8s-local-apply
```

Port-forward the service:

```bash
kubectl port-forward -n devops-playground svc/city-service 8080:80
```

Then open `http://localhost:8080/api/cities`.

### Local Argo CD

Argo CD does not need a cloud server if you install it into your local Kubernetes cluster.

Typical flow:

1. Create a local cluster with `kind` or `minikube`
2. Install Argo CD into that cluster
3. Push this repository to GitHub
4. Replace `REPLACE_WITH_REPO_URL` in [argocd/application.yaml](/Users/abdulsattar/Desktop/Adnan/github%20mcp%20server/argocd/application.yaml:1)
5. Apply the Argo CD application manifest

That gives you a full GitOps loop on your laptop.

## Kubernetes

Update the image in `k8s/deployment.yaml`, then apply:

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

For a purely local cluster, use [k8s/deployment-local.yaml](/Users/abdulsattar/Desktop/Adnan/github%20mcp%20server/k8s/deployment-local.yaml:1) instead.

If you use Minikube:

```bash
minikube service city-service -n devops-playground
```

## Argo CD

1. Push this repo to GitHub.
2. Replace `REPLACE_WITH_REPO_URL` in `argocd/application.yaml`.
3. Apply the Argo CD application:

```bash
kubectl apply -f argocd/application.yaml
```

Argo CD will watch the `k8s/` folder and sync changes.

## GitHub Actions

The workflow in `.github/workflows/ci.yml` will:

- Run unit tests
- Build the Docker image
- Run a basic smoke test against the container

You can extend it later with image push, Helm, or environment promotions.

## SonarQube

This repo includes `sonar-project.properties` and a workflow at `.github/workflows/sonar.yml`.

Set these repository secrets in GitHub before using it:

- `SONAR_HOST_URL`
- `SONAR_TOKEN`

If you want to run SonarQube locally:

```bash
make devops-up
```

Then create a token in SonarQube and add the GitHub secrets.

## What Needs A Server

You do not need a separate server for:

- Python app development
- Unit testing
- Docker builds
- Docker Compose
- SonarQube if you run it locally in Docker
- Kubernetes if you use `kind`, `minikube`, or Docker Desktop Kubernetes
- Argo CD if you install it into that local cluster

You only need hosted infrastructure if you want:

- Shared CI runs in GitHub Actions
- A shared Kubernetes cluster
- A shared SonarQube instance or SonarCloud
- Team-accessible GitOps environments

## Good Next Labs

- Add image push to GitHub Container Registry
- Add Trivy for image and filesystem scanning
- Add Helm charts
- Add staging and production overlays
- Add Prometheus and Grafana
- Add Terraform for cluster or registry setup
