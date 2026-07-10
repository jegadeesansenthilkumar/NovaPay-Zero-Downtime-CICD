\# NovaPay DAST Strategy



\## Overview



This document describes the Dynamic Application Security Testing strategy for the NovaPay Zero-Downtime CI/CD Pipeline project.



DAST evaluates a running application from the outside by sending requests to exposed endpoints and identifying security weaknesses such as insecure headers, unexpected responses, exposed information, input-handling issues, and common web vulnerabilities.



\## Objectives



The NovaPay DAST strategy aims to:



\- Test the running application rather than only source code

\- Detect common web application weaknesses

\- Validate public API behavior

\- Verify exposed endpoints

\- Identify insecure response headers

\- Check input validation

\- Support DevSecOps security gates

\- Produce security evidence for CI/CD reviews



\## Target Application



The NovaPay application is a Flask-based digital banking demonstration API.



The following endpoints are available:



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/` | Application information |

| GET | `/health` | Health verification |

| GET | `/ready` | Readiness verification |

| GET | `/api/balance/<account\_id>` | Sample account balance |

| POST | `/api/transfer` | Sample money transfer |

| GET | `/metrics` | Application metrics |



\## DAST Test Environment



DAST should run against a deployed test or staging environment.



For local Kubernetes testing, the application may be exposed using:



```bash

kubectl port-forward service/novapay-service 8081:80 -n novapay

