# VCC Assignment 3

## Objective
Create a local VM environment, monitor resource usage, and auto-scale to AWS when usage exceeds 75%.

## Architecture
Local VMs → Node Exporter → Prometheus → Grafana → CloudWatch → Auto Scaling → EC2

## Components Used
- VirtualBox (Local VMs)
- Docker (Microservices)
- Prometheus (Monitoring)
- Grafana (Visualization)
- AWS CloudWatch (Metrics)
- AWS Auto Scaling (Scaling)

## How to Run

### 1. Start Services
```bash
docker run -d -p 3000:3000 gateway-service
docker run -d -p 3001:3001 customer-service
docker run -d -p 3002:3002 order-service