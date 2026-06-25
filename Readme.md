# 🐳 Containerization with Docker and Kubernetes

![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat)

> **Task 03 — DevAlpha Internship** A hands-on containerization project demonstrating industry-standard Docker and Kubernetes workflows including image building, container orchestration, and deployment using real-world DevOps practices.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Objectives](#objectives)
- [Tools Used](#tools-used)
- [Project Structure](#project-structure)
- [Step-by-Step Workflow](#step-by-step-workflow)
- [Deployment Architecture](#deployment-architecture)
- [Key Outcomes](#key-outcomes)
- [Project Screenshots](#project-screenshots)
- [How to Clone & Run](#how-to-clone--run)
- [Internship Task Tracker](#internship-task-tracker)
- [Author](#author)

---

## 🔍 Overview

This project demonstrates the full containerization lifecycle of a Python web application — from writing the application code, building a Docker image, defining Kubernetes manifests, and deploying the app on a Kubernetes cluster. It is built as part of the **DevAlpha DevOps Internship Programme** to develop real-world skills in container-based application deployment.

---

## 🎯 Objectives

- Containerize a Python web application using **Docker**
- Write a production-ready **Dockerfile** with best practices
- Define **Kubernetes Deployment** and **Service** manifests
- Deploy and manage the application on a **Kubernetes cluster**
- Understand container orchestration and pod management
- Expose the application externally using a Kubernetes Service

---

## 🛠️ Tools Used

| Tool | Purpose |
|------|---------|
| **Python** | Application language |
| **Docker** | Containerization of the application |
| **Dockerfile** | Instructions to build the Docker image |
| **Kubernetes** | Container orchestration and deployment |
| **kubectl** | CLI to manage Kubernetes resources |
| **Minikube** | Local Kubernetes cluster for testing |
| **deployment.yml** | Kubernetes Deployment configuration |
| **service.yml** | Kubernetes Service to expose the app |

---

## 📁 Project Structure

```
containerization-project/
│
├── app.py                        # Main Python web application
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Docker image build instructions
├── deployment.yml                # Kubernetes Deployment manifest
├── service.yml                   # Kubernetes Service manifest
│
├── Screenshot 2026-06-23 020334.png   # Project screenshots
├── Screenshot 2026-06-23 020454.png
├── Screenshot 2026-06-23 020522.png
├── Screenshot 2026-06-23 020951.png
├── Screenshot 2026-06-23 022737.png
├── Screenshot 2026-06-23 022801.png
├── Screenshot 2026-06-23 022824.png
├── Screenshot 2026-06-23 023839.png
└── Screenshot 2026-06-23 024541.png
```

---

## 🚀 Step-by-Step Workflow

### Phase 1 — Application Setup
```bash
# Install dependencies locally
pip install -r requirements.txt

# Run the app locally to verify
python app.py
```

### Phase 2 — Docker Image Build
```bash
# Build the Docker image
docker build -t containerization-project .

# Verify the image was created
docker images
```

### Phase 3 — Run Docker Container
```bash
# Run the container
docker run -p 5000:5000 containerization-project

# Verify running containers
docker ps
```

### Phase 4 — Kubernetes Deployment
```bash
# Start local Kubernetes cluster
minikube start

# Apply the Deployment manifest
kubectl apply -f deployment.yml

# Apply the Service manifest
kubectl apply -f service.yml
```

### Phase 5 — Verify & Access
```bash
# Check running pods
kubectl get pods

# Check services
kubectl get services

# Access the app via Minikube
minikube service <service-name>
```

---

## 🏗️ Deployment Architecture

```
Developer
    |
    ▼
Write app.py + requirements.txt
    |
    ▼
Build Docker Image (Dockerfile)
    |
    ▼
docker build + docker run (test locally)
    |
    ▼
Push Image to Registry
    |
    ▼
kubectl apply -f deployment.yml
    |
    ▼
kubectl apply -f service.yml
    |
    ▼
✅ App Running on Kubernetes Cluster
```

### Pod & Service Flow

```
Internet
    |
    ▼
Kubernetes Service (service.yml)
    |
    ▼
Kubernetes Deployment (deployment.yml)
    |
    ├── Pod 1 → Docker Container → app.py
    ├── Pod 2 → Docker Container → app.py
    └── Pod 3 → Docker Container → app.py
```

---

## 🏆 Key Outcomes

| Skill | Description |
|-------|-------------|
| **Docker Image Building** | Built a production-ready Docker image from a Python application |
| **Dockerfile Best Practices** | Structured Dockerfile with proper base image, dependencies, and entry point |
| **Kubernetes Deployment** | Defined and applied a Deployment manifest with replica management |
| **Kubernetes Service** | Exposed the application externally using a Service manifest |
| **Container Orchestration** | Managed pods, scaling, and networking through Kubernetes |
| **DevOps Workflow** | Followed a complete containerization pipeline from code to deployment |

---

## 📸 Project Screenshots

Screenshots included in the repository show:

- ✅ Docker image build output
- ✅ Running Docker container
- ✅ Kubernetes pods running (`kubectl get pods`)
- ✅ Kubernetes services (`kubectl get services`)
- ✅ Application accessible via browser
- ✅ Minikube dashboard

---

## 💻 How to Clone & Run

```bash
# Clone the repository
git clone https://github.com/meerabdriz5412/containerization-project.git

# Navigate into the project folder
cd containerization-project

# Install Python dependencies
pip install -r requirements.txt

# Run locally
python app.py
```

**To run with Docker:**
```bash
docker build -t containerization-project .
docker run -p 5000:5000 containerization-project
```

**To deploy on Kubernetes:**
```bash
minikube start
kubectl apply -f deployment.yml
kubectl apply -f service.yml
kubectl get pods
kubectl get services
```

---

## 📊 Internship Task Tracker

| Task | Project | Difficulty | Status |
|------|---------|------------|--------|
| **Task 01** | Version Control Workflow | Beginner | ✅ Completed |
| **Task 02** | CI/CD Pipeline with GitHub Actions | Easy | ✅ Completed |
| **Task 03** | Containerization Project | Intermediate | ✅ Completed |
| **Task 04** | Complete DevOps Infrastructure | Advanced | ⏳ Upcoming |

---

## 👩‍💻 Author

**Meerab Draz** — DevOps Engineer Intern @ DevAlpha

📧 meerabdraz5412@gmail.com | 🔗 [LinkedIn](#) | 🐙 [GitHub](https://github.com/meerabdriz5412) | 🌐 [Portfolio](#)

---

*Built with ❤️ as part of the DevAlpha DevOps Internship Programme*
