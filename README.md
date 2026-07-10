# NovaPay Zero-Downtime CI/CD Pipeline

NovaPay is a DevOps and DevSecOps demonstration project that implements a secure and automated CI/CD workflow for a sample digital banking API.

The project demonstrates application development, automated testing, Docker containerization, security scanning, continuous integration, Kubernetes deployment, health monitoring, readiness verification, rolling updates, operational documentation, and compliance evidence.

## Project Overview

The NovaPay project is designed to simulate a production-style DevOps workflow for a fictional digital banking application.

The application is developed using Python and Flask and provides sample banking API endpoints. Automated tests are implemented using Pytest, while Docker is used to package and run the application as a container.

GitHub Actions is configured to automate the Continuous Integration pipeline. Kubernetes is used to deploy and manage multiple application replicas while supporting health checks, readiness checks, and rolling updates.

The project also includes operational and compliance documentation to demonstrate DevSecOps practices in a banking application environment.

## Features

- Python Flask REST API
- Health check endpoint
- Readiness check endpoint
- Sample account balance API
- Sample money transfer API
- Application metrics endpoint
- Automated unit testing using Pytest
- Docker containerization
- Docker health checks
- GitHub Actions CI pipeline
- Static Application Security Testing using Bandit
- Dependency vulnerability scanning using Safety
- Container image security scanning using Trivy
- Kubernetes namespace configuration
- Kubernetes deployment configuration
- Kubernetes service configuration
- Three application replicas
- Kubernetes readiness probes
- Kubernetes liveness probes
- CPU and memory resource configuration
- RollingUpdate deployment strategy
- Zero-downtime rolling update demonstration
- Kubernetes rollout verification
- Deployment evidence screenshots
- Operations runbook
- Incident response playbook
- Compliance matrix
- Project errata documentation

## Technology Stack

- Python
- Flask
- Pytest
- Docker
- Docker Desktop
- GitHub Actions
- Bandit
- Safety
- Trivy
- Kubernetes
- kubectl
- YAML
- Git
- GitHub

## Project Structure

```text
NovaPay-Zero-Downtime-CICD/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── app.py
│   ├── test_app.py
│   └── requirements.txt
│
├── diagrams/
│
├── docker/
│   └── Dockerfile
│
├── docs/
│
├── k8s/
│   ├── namespace.yaml
│   ├── deployment.yaml
│   └── service.yaml
│
├── policies/
│
├── screenshots/
│   ├── 01-application-v1.0.1-running.png
│   ├── 02-kubernetes-pods-running.png
│   ├── 03-kubernetes-rollout-success.png
│   └── 04-kubernetes-service.png
│
├── scripts/
│
├── .gitignore
├── COMPLIANCE_MATRIX.md
├── ERRATA.md
├── INCIDENT_PLAYBOOK.md
├── README.md
├── RUNBOOK.md
└── SUBMISSION_NOTES.md
```

## Application Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays NovaPay application information |
| GET | `/health` | Application health check |
| GET | `/ready` | Application readiness check |
| GET | `/api/balance/<account_id>` | Returns sample account balance information |
| POST | `/api/transfer` | Simulates a money transfer |
| GET | `/metrics` | Displays application metrics |

## Running the Application Locally

Navigate to the application directory:

```bash
cd app
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
py app.py
```

The application will be available on port `5000`.

## Running Automated Tests

From the main project directory, run:

```bash
py -m pytest app -v
```

The current automated test suite verifies:

- Home endpoint
- Health check endpoint
- Readiness check endpoint
- Money transfer endpoint

Successful local test result:

```text
4 passed
```

## Docker Build

Build application version `1.0.0` from the main project directory:

```bash
docker build -t novapay-app:1.0.0 -f docker/Dockerfile .
```

## Running the Docker Container

Run the application container:

```bash
docker run -d --name novapay-container -p 5000:5000 novapay-app:1.0.0
```

Verify the running container:

```bash
docker ps
```

The container health status should display:

```text
healthy
```

Stop the container:

```bash
docker stop novapay-container
```

Remove the container:

```bash
docker rm novapay-container
```

## CI/CD Pipeline

The GitHub Actions Continuous Integration workflow is configured in:

```text
.github/workflows/ci.yml
```

The configured pipeline performs the following stages:

1. Source code checkout
2. Python environment setup
3. Dependency installation
4. Automated unit testing
5. Static Application Security Testing using Bandit
6. Dependency vulnerability scanning using Safety
7. Docker image build
8. Container image security scanning using Trivy
9. Compliance evidence summary

The workflow is configured to run when code is pushed to the `main` branch or when a pull request targets the `main` branch.

## Security Scanning

The project includes multiple DevSecOps security controls.

### Bandit

Bandit is configured to perform Static Application Security Testing on the Python source code.

### Safety

Safety is configured to check Python dependencies for known security vulnerabilities.

### Trivy

Trivy is configured to scan the NovaPay Docker image for high and critical vulnerabilities.

## Kubernetes Deployment

The Kubernetes configuration files are stored in:

```text
k8s/
```

The project contains:

```text
namespace.yaml
deployment.yaml
service.yaml
```

Apply the Kubernetes configuration using:

```bash
kubectl apply -f k8s/
```

## Kubernetes Namespace

The NovaPay application uses the following namespace:

```text
novapay
```

Verify the namespace:

```bash
kubectl get namespaces
```

## Kubernetes Deployment Configuration

The NovaPay deployment uses:

- 3 application replicas
- RollingUpdate deployment strategy
- Maximum unavailable pods set to 0
- Maximum surge pods set to 1
- Readiness probe
- Liveness probe
- CPU resource requests and limits
- Memory resource requests and limits

Verify the deployment:

```bash
kubectl get deployments -n novapay
```

## Verify Kubernetes Pods

Run:

```bash
kubectl get pods -n novapay
```

The expected result is three application pods in the following state:

```text
READY   STATUS    RESTARTS
1/1     Running   0
1/1     Running   0
1/1     Running   0
```

## Kubernetes Service

The NovaPay application uses a NodePort service.

Verify the service:

```bash
kubectl get service -n novapay
```

The service exposes the application using:

```text
80:30080/TCP
```

## Kubernetes Port Forwarding

The application can be accessed locally using:

```bash
kubectl port-forward service/novapay-service 8081:80 -n novapay
```

The application can then be opened in a browser through local port `8081`.

## Health and Readiness Monitoring

The Kubernetes deployment includes a readiness probe that checks:

```text
/ready
```

The deployment also includes a liveness probe that checks:

```text
/health
```

These probes allow Kubernetes to monitor application availability and determine whether pods are ready to receive traffic.

## Zero-Downtime Rolling Update

The project demonstrates a Kubernetes rolling update from NovaPay application version `1.0.0` to version `1.0.1`.

First, the application version was updated in `app.py`.

The new Docker image was built using:

```bash
docker build -t novapay-app:1.0.1 -f docker/Dockerfile .
```

The Kubernetes deployment was updated using:

```bash
kubectl set image deployment/novapay-deployment novapay-app=novapay-app:1.0.1 -n novapay
```

The rollout status was verified using:

```bash
kubectl rollout status deployment/novapay-deployment -n novapay
```

Successful result:

```text
deployment "novapay-deployment" successfully rolled out
```

After the rolling update:

- All three application pods were running.
- All three pods reported ready status.
- No pod restarts were reported.
- The application was accessible through the Kubernetes service.
- The browser response confirmed application version `1.0.1`.

## Rollback Procedure

If a Kubernetes deployment fails, the previous deployment revision can be restored using:

```bash
kubectl rollout undo deployment/novapay-deployment -n novapay
```

Verify the rollback using:

```bash
kubectl rollout status deployment/novapay-deployment -n novapay
```

## Deployment Evidence

Deployment evidence is stored in the `screenshots` directory.

| Screenshot | Description |
|---|---|
| `01-application-v1.0.1-running.png` | Browser verification of NovaPay version 1.0.1 |
| `02-kubernetes-pods-running.png` | Three Kubernetes pods running successfully |
| `03-kubernetes-rollout-success.png` | Successful Kubernetes rollout status |
| `04-kubernetes-service.png` | NovaPay Kubernetes NodePort service |

## Operations Runbook

The `RUNBOOK.md` document provides procedures for:

- Automated testing
- Application execution
- Docker image building
- Docker container management
- Application log inspection
- Kubernetes deployment
- Rollout monitoring
- Deployment rollback
- Troubleshooting
- Recovery verification

## Incident Response Playbook

The `INCIDENT_PLAYBOOK.md` document provides procedures for:

- Incident detection
- Initial assessment
- Severity classification
- CI/CD pipeline failures
- Docker incidents
- Kubernetes incidents
- Failed deployments
- Rollback procedures
- Security incidents
- Recovery
- Post-incident review
- Escalation

## Compliance Matrix

The `COMPLIANCE_MATRIX.md` document maps project controls to their:

- Requirements
- Implementation
- Evidence
- Current status

## Project Errata

The `ERRATA.md` document records deliberate technical errors identified during assessment analysis and their corrections.

## Current Project Status

### Completed and Locally Verified

- Flask application development
- REST API endpoints
- Automated unit testing
- Docker installation and configuration
- Docker image creation
- Docker container deployment
- Docker health checks
- GitHub Actions CI workflow configuration
- Kubernetes installation and configuration
- Kubernetes namespace creation
- Kubernetes deployment
- Kubernetes service
- Three application replicas
- Readiness probes
- Liveness probes
- Resource requests and limits
- RollingUpdate strategy
- Version 1.0.0 to 1.0.1 rolling update
- Kubernetes rollout verification
- Deployment evidence screenshots
- Operations runbook
- Incident response playbook
- Compliance matrix
- Project errata documentation

### Configured but Awaiting GitHub Execution Verification

- GitHub Actions workflow
- Bandit security scan
- Safety dependency scan
- Trivy container image scan

### Remaining Assessment Work

- Blue-green deployment implementation
- Canary deployment implementation
- Automated rollback triggers
- Prometheus alerting rules
- Zero-downtime database migration strategy
- Policy and compliance gates
- Integration and contract testing
- DAST implementation
- Observability documentation
- DORA metrics
- Architecture diagrams
- GitHub upload and CI verification
- Final submission verification

## Purpose

This project was developed as part of a DevOps and Cloud Engineering internship assessment to gain practical experience with:

- CI/CD pipeline design
- Application containerization
- Automated testing
- DevSecOps security controls
- Kubernetes deployment
- Zero-downtime deployment concepts
- Operational documentation
- Incident response
- Compliance evidence

## Author

**Jegadeesan S**

Computer Science Engineering Student

## Disclaimer

NovaPay is a demonstration application created for educational and internship assessment purposes.

The application does not process real financial transactions or store actual banking information.