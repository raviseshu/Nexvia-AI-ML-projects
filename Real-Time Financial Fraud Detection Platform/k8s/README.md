# Kubernetes Deployment

This folder contains the intended Kubernetes deployment design.

## Start Minikube

```bash
minikube start
```

## Apply manifests

```bash
kubectl apply -f k8s/
kubectl get pods
kubectl get services
```

## Access API

```bash
kubectl port-forward svc/fraud-api 8000:8000
```

## Status

Kubernetes deployment was not verified in Minikube within the project timeline.
The manifests document the intended deployment architecture.
