
# Cloud Lab Submission — Kubernetes: From Your Computer to Amazon EKS

- **Student name:** TANG NAKRY
- **Student ID:** e20220304
- **Learner Lab username:** voclabs/user5623394=TANG_NAKRY
- **Date completed:** 26 December 2026
- **Team:** Team 4

---

## Part 1 — Local Kubernetes

### Local Kubernetes cluster

![Local Kubernetes cluster](images/01-local-cluster.png)

I successfully configured my local Kubernetes cluster and verified that it was running.

### Campus Tickets v1

![Campus Tickets v1](images/02-local-v1.png)

I built the Docker image and deployed the Campus Tickets application locally using Kubernetes.

### Self-healing

![Self-healing](images/03-self-healing.png)

I manually deleted an application pod. Kubernetes automatically created a replacement pod to maintain the desired number of replicas.

### Scaling

I increased and decreased the number of replicas using the `kubectl scale` command. Kubernetes automatically adjusted the number of running pods.

### Rolling update and rollback

![Campus Tickets v2](images/04-local-v2.png)

I updated the application from v1 to v2, which changed the header to green. I also tested rollback and restored the application to v2 afterward.

---

## Part 2 — Amazon EKS

### EKS cluster

![Amazon EKS cluster](images/05-eks-cluster.png)

- **Cluster name:** tickets-eks
- **Region:** us-east-1
- **Kubernetes version:** 1.37
- **Cluster role:** LabEksClusterRole

### Amazon ECR image

![Amazon ECR image](images/06-ecr-image.png)

I built the Campus Tickets v2 Docker image using AWS CloudShell and pushed it to Amazon ECR.

- **Repository name:** tickets-web
- **Image tag:** v2

### EKS worker nodes

![EKS worker nodes](images/07-eks-nodes.png)

- **Node group name:** tickets-nodes
- **Node role:** LabEksNodeRole
- **Instance type:** t3.medium
- **Number of nodes:** 2
- **Operating system:** Amazon Linux 2023

Both worker nodes successfully reached the Ready state.

### Deployment and LoadBalancer

![AWS LoadBalancer](images/08-load-balancer.png)

I deployed the Campus Tickets v2 application with three replicas and exposed it using a Kubernetes LoadBalancer Service on port 8080.

Commands used to deploy the application:

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl rollout status deployment/tickets-web
kubectl get deployments
kubectl get pods -o wide
kubectl get svc tickets-web
```

### Load spreading test

```bash
LB=$(kubectl get svc tickets-web -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')

for i in {1..20}; do
  curl -sS --max-time 10 "http://$LB:8080/whoami"
done
```

The test returned 20 successful responses from three different application pods running across two worker nodes.

---

## Questions

### 1. What is the difference between a Docker container and a Kubernetes pod?

A Docker container runs an application in an isolated environment. A Kubernetes pod is the smallest deployable unit in Kubernetes and can contain one or more containers that share networking and storage.

### 2. How does Kubernetes provide self-healing?

Kubernetes monitors the desired number of replicas. If a pod fails or is deleted, the Deployment controller and ReplicaSet ensure that a replacement pod is created automatically.

### 3. What is the difference between scaling and a rolling update?

Scaling changes the number of application replicas. A rolling update gradually replaces existing pods with updated pods while attempting to maintain application availability.

### 4. What is the purpose of Amazon ECR?

Amazon ECR stores and manages container images. Kubernetes worker nodes can pull these images when creating application pods.

### 5. What is the purpose of a LoadBalancer Service?

A LoadBalancer Service exposes an application externally and distributes incoming traffic to available application pods through the cloud load balancer and Kubernetes networking.

### 6. What happens when a Kubernetes worker node is drained?

The node is marked as unschedulable, and eligible application pods are evicted. Kubernetes can create replacement pods on other available worker nodes.

---

## Problems and how I solved them (optional)

- I encountered an incorrect file path when editing `deployment.yaml`. I solved it by checking my current working directory and using the correct relative path.
- The application deployment was not found in my EKS cluster. I checked the Kubernetes context and discovered that my teammate was using a separate cluster. I then deployed the application independently on my own cluster.
- I verified load spreading by sending 20 requests to the `/whoami` endpoint and comparing the returned pod and node names.

## AI note (optional)

An AI tool suggested checking the Kubernetes context and listing deployments across all namespaces to investigate why the application was not found.

I verified the suggestion using:

```bash
kubectl config current-context
kubectl get deployments -A
kubectl get svc -A
```

The results confirmed that my EKS cluster did not yet contain the application deployment.

## Clean up

- [x] Required screenshots captured and saved.
- [x] AWS Academy Learner Lab Reset initiated.
- [x] AWS resource cleanup verified.
