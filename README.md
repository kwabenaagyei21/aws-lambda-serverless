# AWS Lambda & Serverless

Module 05 of the Codomax AWS Cloud & DevOps internship. This fictional IT service desk demo uses API Gateway to route browser requests to a Python Lambda function. Lambda runs when invoked and returns the HTML page or a JSON response. The demo stores no user data and requires no database.

| HTTP route | Result |
| --- | --- |
| `GET /` | Live demo page |
| `GET /api/status?service=payroll` | JSON status for the sample payroll portal |
| `GET /api/status?service=unknown` | JSON validation error with HTTP 400 |

## 1. Create and test the Lambda function

1. In the AWS console, select **US East (Ohio)** if you are continuing in the same Region as your earlier modules. Open **Lambda → Functions → Create function → Author from scratch**.
2. Name it `module-05-service-status` and select a supported **Python 3** runtime, such as **Python 3.13**. Use the option to create a new role with basic Lambda permissions. The function needs no application permissions beyond the basic logging role.
3. After creation, open **Code → Upload from → .zip file** and choose **`lambda-deployment.zip`** from the extracted project folder. The handler should be **`lambda_function.lambda_handler`** in **Runtime settings**. Use the inner ZIP as supplied.
4. On **Test**, create an event using the contents of `sample-event.json`. Run it and look for `statusCode: 200` and `Degraded` inside the JSON-encoded body. Test the page by changing `rawPath` and `requestContext.http.path` to `/`, setting `routeKey` to `GET /`, and running again. The response body should contain HTML.

## 2. Set up the HTTP API

1. In the same Region, open **API Gateway → Create API**. Find the **HTTP API** option and click **Build**. Name the API `module-05-service-status-api`.
2. Add a **Lambda** integration for `module-05-service-status`. Use **payload format 2.0** if prompted.
3. Under **Configure routes**, add **GET /** and **GET /api/status**. Attach both to the same integration. If you create the API first, add or attach the routes on the API’s **Routes** page. The console can add the permission for API Gateway to invoke Lambda when you configure the integration.
4. Keep the **`$default`** stage with **Auto-deploy** enabled. Both routes are publicly callable so the reviewer can open the demo without a login. They serve read-only fictional data.

## 3. Test and submit

1. In API Gateway, find the **Invoke URL** for the **`$default`** stage. Open that HTTPS address in Chrome with a trailing slash to test the web page. Select a service and click **Check status**. For the raw response, append **`api/status?service=payroll`** and look for the JSON result.
2. If you see a 404, check the route path, method, and stage. If the gateway returns 500 or 502, check the route integration, invoke permission, Lambda handler, and CloudWatch Logs.
3. Submit the new GitHub repository URL after uploading the four source/documentation files (`index.html`, `lambda_function.py`, `sample-event.json`, and `README.md`). Submit the working HTTPS **Invoke URL** as **Live Website**. Publish a LinkedIn post with **Codomax Digital Solutions** tagged and copy its URL.

You can preview the page locally by opening `index.html`. The live status check requires the deployed API. Review [API Gateway pricing](https://aws.amazon.com/api-gateway/pricing/) and [Lambda pricing](https://aws.amazon.com/lambda/pricing/) for your plan before deploying. Keep the demo available for review, then follow your lab’s cleanup guidance.

## AWS references

- [Create an HTTP API and attach routes to Lambda](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-dynamo-db.html)
- [Lambda proxy integrations and payload format 2.0](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-develop-integrations-lambda.html)
- [HTTP API stages](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-stages.html)
- [Python deployment ZIPs](https://docs.aws.amazon.com/lambda/latest/dg/python-package.html)
