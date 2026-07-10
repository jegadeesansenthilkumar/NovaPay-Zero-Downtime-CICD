\# NovaPay Operations Runbook



\## Overview



This runbook provides operational procedures for building, testing, deploying, monitoring, troubleshooting, and rolling back the NovaPay application.



\## Prerequisites



Before working with the NovaPay application, ensure the following tools are available:



\- Python

\- pip

\- Docker Desktop

\- Git

\- GitHub

\- Kubernetes tools for the deployment stage



\## 1. Run Automated Tests



From the main project directory, execute:



```bash

py -m pytest app -v

