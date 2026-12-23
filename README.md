
# AWS Lambda CI/CD Pipeline with GitHub Actions

## Project Overview

This project demonstrates an automated serverless CI/CD pipeline using GitHub Actions, Python, AWS Lambda, and AWS IAM.

The pipeline automatically tests, packages, authenticates, and deploys application code to AWS Lambda whenever relevant changes are pushed to the main branch.

## Project Objectives

- Implement continuous integration and continuous deployment.
- Automate serverless application deployments.
- Configure least-privilege AWS IAM permissions.
- Manage deployment credentials using GitHub Secrets.
- Validate deployed applications using AWS CLI.
- Demonstrate repeatable and automated deployments.

## Architecture

```mermaid
flowchart TD
    A[Developer - VS Code] --> B[Git Commit and Push]
    B --> C[GitHub Repository]
    C --> D[GitHub Actions]
    D --> E[Python Application Testing]
    E --> F[Install Dependencies]
    F --> G[Create ZIP Package]
    G --> H[AWS IAM Authentication]
    I[GitHub Secrets] --> H
    H --> J[Deploy to AWS Lambda]
    J --> K[Verify Deployment]
    K --> L[Functional Testing with AWS CLI]
```

## Technologies Used

| Technology | Purpose |
|---|---|
| AWS Lambda | Serverless application hosting |
| GitHub Actions | CI/CD automation |
| AWS IAM | Least-privilege access control |
| GitHub Secrets | Deployment credential management |
| Python 3.12 | Application development |
| YAML | Workflow configuration |
| Git | Version control |
| AWS CLI | Deployment and functional validation |
| VS Code | Development environment |

## Repository Structure

```text
GitHub-Actions-Workflow/
├── .github/
│   └── workflows/
│       ├── main.yaml
│       └── lambda-deploy.yaml
├── lambda/
│   ├── lambda_function.py
│   └── requirements.txt
├── .gitignore
└── README.md
```

## CI/CD Pipeline Stages

1. Detect changes pushed to the main branch.
2. Check out the source code.
3. Configure the Python environment.
4. Execute an automated application test.
5. Install application dependencies.
6. Create a ZIP deployment package.
7. Authenticate to AWS.
8. Update the AWS Lambda function.
9. Wait for the deployment to complete.
10. Perform functional validation using AWS CLI.

## AWS Configuration

- Function: my-test-cicd-lambda
- Region: us-east-2 (Ohio)
- Runtime: Python 3.12
- Architecture: ARM64
- Deployment type: ZIP package
- Environment: Development

## Security Implementation

- Dedicated IAM deployment identity.
- Least-privilege permissions scoped to the Lambda function.
- AWS credentials stored in GitHub Secrets.
- Read-only GitHub repository workflow permissions.
- Sensitive local artifacts excluded through .gitignore.
- Separation of administrative and deployment identities.

## Deployment Results

| Application Version | Workflow Duration | Result |
|---|---|---|
| Version 1.0 | 26 seconds | Successful |
| Version 2.0 | 21 seconds | Successful |

Both application versions were deployed automatically and validated using AWS CLI.

Version 2.0 demonstrated continuous deployment without manually uploading application code to AWS.

## Application Response

```json
{
  "message": "Version 2.0 deployed automatically!",
  "project": "AWS Lambda CI/CD Pipeline",
  "author": "Julius Otega",
  "version": "2.0",
  "deployment": "Automated using GitHub Actions",
  "environment": "Development"
}
```

## Key Learning Outcomes

- GitHub Actions workflow development.
- Event-driven CI/CD automation.
- Serverless application deployment.
- Python application testing.
- AWS IAM security configuration.
- Deployment troubleshooting.
- Automated infrastructure interactions.
- Application validation using AWS CLI.

## Future Enhancements

- Replace long-lived AWS credentials with GitHub OIDC.
- Implement automated security scanning.
- Expand Python unit test coverage.
- Introduce staging and production environments.
- Implement Lambda versioning and aliases.
- Add automated rollback capabilities.
- Integrate Amazon CloudWatch monitoring.
- Provision infrastructure using Terraform.

## Author

Julius Otega

Cloud Engineering | Cloud Security | DevSecOps

Built as part of the Soleyman Cloud & AI Engineering Academy.

GitHub: https://github.com/jotega2000
