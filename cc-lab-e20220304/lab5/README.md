# Cloud Lab 5 Submission — AWS Database Lab

- **Student name:** Tang Nakry
- **Student ID:** e20220304
- **Learner Lab user name:** voclabs/user5623394=TANG_NAKRY
- **Date completed:** 2026-11-30

---

## 1. Security Group Rules

`aws-database-options-security-group` with its inbound rules (SSH port 22, Custom TCP ports 8000 and 5173) and its outbound rule.

![Security group rules](images/01-security-group.png)

## 2. EC2 Instance Running

`aws-database-options-lab-instance` in the **Running** state with `aws-database-options-security-group` attached.

![EC2 instance running](images/02-ec2-running.png)

## 3. S3 Bucket

The `clab-imagestore-5623394` bucket with its public access settings and bucket policy visible.

![S3 bucket permissions](images/03-s3-bucket.png)

## 4. RDS DB Instance

`aws-dbo-sql` with the status **Available** and its endpoint visible.

![RDS DB instance](images/04-rds-sql.png)

## 5. Aurora DB Status

The `aws-dbo-aurora` cluster with the status **Available** and its writer and reader endpoints visible.

![Aurora DB status](images/05-aurora-cluster.png)

## 6. DynamoDB Table

The `posts` table with the status **Active** and its partition key `post_id` visible.

![DynamoDB table](images/06-dynamodb-table.png)

## 7. Application Configuration and Testing

The EC2 instance terminal after `npm start`, showing that the application started.

![Application started in the terminal](images/07-app-start.png)

The application running in the browser at `http://44.211.132.30:5173`, with the address bar visible.

![Application in the browser](images/08-app-browser.png)

## 8. Final Infrastructure

One collage of the resources created: EC2 instance, security group, RDS and Aurora databases, DynamoDB table and S3 bucket.

![Final infrastructure](images/09-final-infrastructure.png)

## 9. Signup and Sample Post

The signup or login page and a sample post created using the social media application.

![Signup and sample post](images/10-signup-post.png)


---

## Questions

### 1. Signup writes to the Aurora writer endpoint and login reads from the reader endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?

**Answer:** The writer instance also handles requests from the reader endpoint because there is no Aurora Replica. The writer instance supports both reading and writing data, so signup and login can still work normally.

### 2. A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?

**Answer:** The `user_post` table in RDS stores the post ID and the username of the person who created the post. The `posts` table in DynamoDB stores the post ID, title, content and media URL. The `/get_posts` endpoint combines the data from both databases using the matching post ID.

### 3. The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?

**Answer:** Both posts will have the same ID because the ID does not include the date. This can cause a duplicate primary key error in RDS or overwrite an existing item in DynamoDB if an unconditional write is used. Using a UUID or a more precise timestamp that includes the date can help prevent this problem.

### 4. Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?

**Answer:** DynamoDB is suitable for storing flexible data such as post content and media URLs. It can handle large amounts of data and scale easily when more users create posts. RDS is used for structured relational data, while DynamoDB is used for flexible post data.

### 5. The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.

**Answer:**

- **Plain-text passwords:** If someone gains access to the database, they can read the users' passwords directly. Passwords should be securely hashed before being stored.
- **Public S3 bucket:** Anyone who knows the object URL can access the uploaded files. This could expose private or sensitive information.

