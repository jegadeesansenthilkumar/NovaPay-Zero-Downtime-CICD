\# NovaPay Project Submission Notes



\## Project Information



\*\*Project Title:\*\* NovaPay Zero-Downtime CI/CD Pipeline with Compliance Gates for Banking Applications



\*\*Project Category:\*\* Cloud and DevOps Engineering



\*\*Application:\*\* NovaPay Digital Bank Demo API



\*\*Author:\*\* Jegadeesan S



\## Project Objective



The objective of this project is to design and implement a DevSecOps workflow for the fictional NovaPay Digital Bank.



The project demonstrates automated testing, Docker containerization, CI/CD automation, security scanning, Kubernetes deployment, health monitoring, readiness verification, rolling updates, operational documentation, and compliance evidence.



\## Completed Components



The following project components have been implemented:



\- Python Flask banking demonstration API

\- Application health endpoint

\- Application readiness endpoint

\- Sample account balance endpoint

\- Sample money transfer endpoint

\- Prometheus-style metrics endpoint

\- Automated unit testing using Pytest

\- Docker containerization

\- Docker health checks

\- GitHub Actions CI workflow configuration

\- Static Application Security Testing configuration using Bandit

\- Dependency vulnerability scanning configuration using Safety

\- Container vulnerability scanning configuration using Trivy

\- Kubernetes namespace

\- Kubernetes deployment

\- Kubernetes service

\- Three application replicas

\- Kubernetes readiness probe

\- Kubernetes liveness probe

\- Kubernetes resource requests and limits

\- Kubernetes RollingUpdate strategy

\- Zero-downtime rolling update demonstration

\- Deployment from application version 1.0.0 to 1.0.1

\- Kubernetes rollout verification

\- Operations runbook

\- Incident response playbook

\- Compliance matrix

\- Project errata documentation

\- Deployment evidence screenshots



\## Application Testing



Automated tests were executed using:



```bash

py -m pytest app -v

