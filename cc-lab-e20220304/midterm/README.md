# Midterm Practical Exam — Variant 9 (Course Enrollments in DynamoDB with an Instance Role)

- **Student name:** Tang Nakry
- **Student ID:** e20220304
- **Learner Lab user name:** voclabs/user5623394=TANG_NAKRY
- **Date completed:** December 4, 2026

## 1. Custom VPC & /26 Subnets

![data-vpc subnets and route table](images/01-data-vpc-subnets.png)

## 2. Table Design

![enrollments keys, on-demand and PITR](images/02-enrollments-table.png)

## 3. Instance Role, No Keys

![LabRole on ddb-client, no stored keys](images/03-instance-role-no-keys.png)

## 4. Batch Data Load

![batch-write-item and 6 items](images/04-batch-write-items.png)

## 5. Access Patterns

![Query by student and by course prefix](images/05-query-by-student.png)

![course-index and query by course](images/06-gsi-query-course.png)

## 6. Safe Writes

![Duplicate refused](images/07-duplicate-refused.png)

![Update and final count](images/08-update-and-count.png)

## 7. README Question

**Why a GSI and not a Scan (1–3 sentences):**

The base table cannot query by course alone because its partition key is `student_id`, while `course_code` is the sort key. A Global Secondary Index (GSI) with `course_code` as its partition key allows us to query all students enrolled in a specific course efficiently. A Scan with a filter must read all items before filtering, which makes it slower and more expensive when the table contains millions of records.

## Clean-Up Confirmation

- [x] `ddb-client`, `enrollments`, `cli-sg`, `data-igw`, and `data-vpc` deleted.