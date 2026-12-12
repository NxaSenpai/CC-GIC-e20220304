# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** TANG Nakry
- **Student ID:** e20220304
- **Learner Lab user name:** voclabs/user5623394=TANG_NAKRY
- **Bucket name:** my-bucket-365428176148
- **Date completed:** December 12, 2026

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

I uploaded three different types of files:

| File | Folder created |
|---|---|
| test.png | png/ |
| test.pdf | pdf/ |
| test.txt | txt/ |

The Lambda function automatically moved each file into its corresponding folder based on its file extension.

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

The CloudWatch logs showed the following results:

- We have 1 pdf file(s).
- We have 1 png file(s).
- We have 1 txt file(s).

This confirms that the Lambda function successfully organized and counted the uploaded files.

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

### 1. Describe, step by step, what happens from the moment you click Upload until the log line appears in CloudWatch. Name each AWS service involved.

1. The user uploads a file to an Amazon S3 bucket.
2. Amazon S3 detects the PUT event and triggers AWS Lambda.
3. AWS Lambda receives the bucket name and file name from the event.
4. The Lambda function checks the file extension.
5. The function copies the file into its corresponding folder and deletes the original file.
6. The function counts the number of files in each folder.
7. Amazon CloudWatch Logs receives and displays the results printed by the Lambda function.

AWS IAM provides the permissions through LabRole so that Lambda can access S3 and write logs to CloudWatch.

### 2. Why was the trigger limited to PUT events? What would happen with All object create events?

The trigger was limited to PUT events because we only want Lambda to run when a new file is uploaded using PUT.

The Lambda function copies files within the same S3 bucket. If All object create events were selected, the copied file would trigger Lambda again.

This could cause repeated executions, errors, unnecessary retries, and additional AWS costs.

### 3. The function uses LabRole. Which two permissions does this role need for the function to work?

- Amazon S3 permissions: Allow Lambda to read, copy, delete, and list objects in the S3 bucket.
- Amazon CloudWatch Logs permissions: Allow Lambda to create log groups, create log streams, and write log messages.

### 4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

AWS Lambda runs the code automatically when an event occurs. AWS manages the servers and infrastructure for us.

We pay for the number of function requests and the computing resources used during execution. Other services, such as S3 and CloudWatch, may also have their own charges.

This is called serverless computing.

## Problems and how I solved them (optional)

During the first test, I uploaded a file named cover_F&B.png. The Lambda function failed to move the file, and CloudWatch displayed a NoSuchKey error.

The likely cause was the special character in the file name, because the function did not decode the S3 object key.

I deleted the original uploaded file, renamed it to test.png, and uploaded it again. The Lambda function successfully moved the file into the png/ folder.

I also uploaded PDF and TXT files to confirm that the function worked with different file types.

## AI note (optional)

The AI tool suggested using a simple file name without spaces or special characters to solve the NoSuchKey error.

I checked this suggestion by uploading the renamed file and verifying that Lambda moved it into the correct folder. I also checked CloudWatch Logs to confirm that the function successfully counted the files.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.