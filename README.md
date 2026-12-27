# DevOps Pipeline

A Jenkins CI/CD pipeline that tests, builds and deploys a Flask app with Docker.

**Flow:** GitHub → Test (pytest) → Build (Docker) → Deploy (container)

**Tools:** Python, Flask, Docker, Jenkins, Git

Run `docker build -t devops-app .` and `docker run -p 5000:5000 devops-app`, then open http://localhost:5000

## Problem found and fixed
The first Jenkins build failed because pip could not resolve DNS inside the Docker build container. I fixed it by building with `--network=host`.


## Pipeline Workflow

```mermaid
flowchart LR
    A[Developer] -->|git push| B[GitHub]
    B --> C[Jenkins]
    C --> D[Test with pytest]
    D --> E[Build Docker image]
    E --> F[Deploy container]
    F --> G[App on port 5000]
```
