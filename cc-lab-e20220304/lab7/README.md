# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** TANG Nakry
- **Student ID:** e20220304
- **Learner Lab user name:** voclabs/user5623394=TANG_NAKRY
- **Date completed:** December 23, 2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

### 1. Apple / Red and Apple / Green are two separate items. Why does DynamoDB accept two items with the same Name?

Because the Fruits table has a partition key called Name and a sort key called Color. DynamoDB uses both keys together to uniquely identify each item. Therefore, Apple / Red and Apple / Green are two different items.

### 2. Your API's GET method sends a POST request to DynamoDB. Explain why.

Because DynamoDB uses HTTP POST requests for its API operations, including GetItem. API Gateway receives a GET request from the client and translates it into a POST request to DynamoDB.

### 3. What does a mapping template do? Use your GET template as the example: where does each value come from?

A mapping template transforms the incoming API request into the JSON format required by DynamoDB.

In my GET mapping template:
- TableName comes from the DynamoDB table name, Fruits.
- Name comes from the URL path parameter {name}.
- Color comes from the URL query string parameter color.

These values are used to create a GetItem request for DynamoDB.

### 4. What happened when you called GET /fruit/Apple without the color parameter? Why?

The request failed because the color parameter was missing. The Fruits table requires both Name and Color to identify an item. Without Color, DynamoDB cannot perform the GetItem operation with the complete primary key.

### 5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

One advantage is that it reduces infrastructure costs and complexity because there is no need to create or maintain a Lambda function or server.

One limitation is that it provides less flexibility for complex business logic, custom validation, and data processing.

## Problems and how I solved them (optional)

I had difficulty entering the resource path at first. I solved this by creating the parent resource `/fruit` first and then creating the child resource `/{name}`.

I also configured the mapping templates and request parameters to connect API Gateway with DynamoDB successfully.

## AI note (optional)

I used ChatGPT to help understand API Gateway resource paths and DynamoDB mapping templates. I checked the suggestions by testing my GET and POST requests in AWS CloudShell and confirming that the responses returned HTTP Status 200.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.