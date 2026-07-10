\# NovaPay Rollback Strategy



\## Overview



This document describes the rollback strategy implemented for the NovaPay Zero-Downtime CI/CD Pipeline project.



The purpose of the rollback strategy is to restore the application to a previously stable version when a deployment failure, application error, health check failure, or unexpected production issue occurs.



The NovaPay project uses Kubernetes deployment mechanisms, automated rollback scripts, readiness probes, liveness probes, and controlled deployment strategies to improve application availability and deployment reliability.



\---



\## Rollback Objectives



The primary objectives of the NovaPay rollback strategy are:



\- Minimize application downtime.

\- Restore the last stable application version.

\- Reduce the impact of failed deployments.

\- Provide a documented recovery procedure.

\- Verify application health after rollback.

\- Maintain application availability during deployment failures.



\---



\## Kubernetes Rollback Mechanism



Kubernetes maintains deployment revision history, allowing a deployment to return to a previous version.



The primary rollback command used by the NovaPay project is:



```bash

kubectl rollout undo deployment/novapay-deployment -n novapay

