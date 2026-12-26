# Cloud Lab 8 Submission — Cost Estimation

- **Student name:** TANG NAKRY
- **Student ID:** e20220304
- **Date completed:** December 26, 2026
- **Public estimate link:** [View AWS Cost Estimate](https://calculator.aws/#/estimate?id=1f99603b23c1bcac362a4f781c3b5e8eb1761b39)
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.28 |
| Amazon RDS for MySQL | 285.07 | 3,420.84 |
| **Total** | **368.73** | **4,424.76** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

### 1. Which service costs the most in your estimate? Give one reason from its configuration.

Amazon RDS for MySQL is the most expensive service, costing $285.07 per month. One reason is that it uses a Multi-AZ deployment, which maintains a standby database instance in another Availability Zone to improve availability and reliability.

### 2. Change the RDS deployment from Multi-AZ to Single-AZ (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?

The monthly RDS cost decreases from $285.07 to [SINGLE-AZ COST] when changing from Multi-AZ to Single-AZ.

By choosing Single-AZ, we lose the standby database instance in another Availability Zone and automatic failover to that standby. This reduces high availability and fault tolerance and may result in longer downtime during failures.

### 3. The EC2 workload uses Daily spike traffic (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?

Daily spike traffic is cheaper because the application runs one EC2 instance during normal traffic and uses a second instance only during peak hours. This reduces the total number of instance-hours compared with running two instances continuously, resulting in lower On-Demand computing costs.

### 4. Why is it useful to estimate the cost of an architecture before deploying it?

Estimating costs before deployment helps organizations plan their budgets, compare different configurations, identify expensive services, and avoid unexpected AWS bills. It also helps balance application performance, availability, and cost before creating actual cloud resources.

## AI note (optional)

I used ChatGPT to guide me through the AWS Pricing Calculator configuration and verify the required settings. One suggestion was to use Daily spike traffic instead of constant usage for EC2. I checked this suggestion against the lab instructions and verified the workload settings in the AWS Pricing Calculator.