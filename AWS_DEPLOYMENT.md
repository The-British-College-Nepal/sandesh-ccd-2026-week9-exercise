# Week 9 AWS Lambda & API Gateway Deployment Evidence

Fill out every field below after deploying `lambda_function.py` to **AWS Lambda (Python 3.12)**, connecting **Amazon API Gateway**, testing live, and deleting the API & Lambda function.

- **Student Name:** Sandesh Basnet
- **Student ID:** 77576075
- **AWS Region:** Asia Pacific (Sydney), ap-southeast-2
- **Lambda Function Name:** ccd-calculator-lambda
- **API Gateway Invoke URL:** https://d721mz2p1c.execute-api.ap-southeast-2.amazonaws.com
- **Cleanup Confirmed (API Gateway & Lambda Deleted):** Yes. The API and Lambda function were deleted and no longer appeared in the AWS CLI listings.

## Reflection & Observations
1. curl "https://d721mz2p1c.execute-api.ap-southeast-2.amazonaws.com/calc?a=12&b=8&op=add" returned {"a":12.0,"b":8.0,"op":"add","result":20.0}. POST division returned 5 and GET path multiplication returned 42. Division by zero returned HTTP 400.
2. Lambda charges for requests and execution duration, measured in millisecond increments and based on configured memory. The EC2 instance used by Elastic Beanstalk can accrue charges while idle.
3. Lambda assumed a dedicated execution role for writing CloudWatch logs. A separate Lambda resource policy allowed only the lab HTTP API to invoke the function.
4. A cold start occurs when Lambda has to initialize a new runtime before processing a request, such as when traffic resumes after idle time or concurrency increases.
5. I verified deletion through AWS CLI listings and removed the lab log group and execution role.
