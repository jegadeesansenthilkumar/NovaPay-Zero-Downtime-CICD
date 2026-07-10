\# NovaPay Observability and DORA Metrics



\## Overview



This document describes the observability strategy and DORA metrics approach for the NovaPay Zero-Downtime CI/CD Pipeline project.



Observability helps teams understand application health, deployment behavior, system performance, and incident impact.



DORA metrics help measure DevOps delivery performance.



\## Observability Objectives



The NovaPay observability strategy focuses on:



\- Application health visibility

\- Deployment visibility

\- Error detection

\- Incident response support

\- Performance monitoring

\- Rollout verification

\- Recovery verification



\## Application Health Endpoints



NovaPay provides the following endpoints:



| Endpoint | Purpose |

|---|---|

| `/health` | Confirms the application process is healthy |

| `/ready` | Confirms the application is ready to receive traffic |

| `/metrics` | Provides basic application metrics |



\## Kubernetes Observability



Kubernetes provides operational visibility through:



```bash

kubectl get pods -n novapay

kubectl get deployments -n novapay

kubectl get service -n novapay

kubectl describe deployment novapay-deployment -n novapay

kubectl rollout status deployment/novapay-deployment -n novapay

kubectl logs <pod-name> -n novapay

