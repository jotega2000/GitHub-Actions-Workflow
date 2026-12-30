
# Secure AWS CI/CD Automation with GitHub Actions, Lambda, CloudFormation and OIDC

**Automated Application Deployment | Infrastructure Lifecycle Management | DevSecOps**

## Project Overview

This project demonstrates the design and implementation of automated AWS application and infrastructure deployment pipelines using GitHub Actions, AWS Lambda, AWS CloudFormation, Amazon S3, AWS IAM, and OpenID Connect (OIDC).

The implementation combines serverless application delivery, Infrastructure as Code (IaC), federated authentication, automated pull request testing, temporary infrastructure provisioning, deployment verification, and automated resource cleanup.

The project also documents practical troubleshooting involving AWS authentication, IAM trust policies, Service Control Policy (SCP) restrictions, workflow encoding, GitHub permissions, and infrastructure lifecycle management.

## Project Highlights

- Automated AWS Lambda application deployments.
- Event-driven CI/CD workflows with path filtering.
- Automated application testing and deployment packaging.
- Infrastructure as Code using AWS CloudFormation.
- Federated AWS authentication using GitHub OIDC.
- Temporary AWS credentials through AWS STS.
- Pull request-driven infrastructure provisioning.
- Secure Amazon S3 infrastructure configuration.
- Automated deployment and cleanup status comments.
- Pull request-specific concurrency management.
- Automated infrastructure deletion.
- AWS CLI deployment and resource verification.
- Practical DevSecOps troubleshooting.

## Technologies Used

| Technology | Purpose |
|---|---|
| GitHub Actions | CI/CD workflow orchestration |
| AWS Lambda | Serverless application hosting |
| AWS CloudFormation | Infrastructure as Code |
| Amazon S3 | Temporary storage infrastructure |
| AWS IAM | Identity and access management |
| AWS STS | Temporary AWS credentials |
| OpenID Connect | Federated authentication |
| GitHub Secrets | Lambda deployment credential management |
| Python 3.12 | Serverless application development |
| JavaScript | Automated pull request commenting |
| YAML | Workflow and infrastructure configuration |
| AWS CLI | Deployment and resource verification |
| Git and GitHub | Version control and collaboration |
| VS Code | Development environment |
| Actionlint | GitHub Actions workflow validation |

## Repository Structure

```text
GitHub-Actions-Workflow/
|
|-- .github/
|   |-- workflows/
|       |-- main.yaml
|       |-- lambda-deploy.yaml
|       |-- cloudformation-pr.yaml
|
|-- cloudformation/
|   |-- template.yaml
|
|-- iam/
|   |-- cloudformation-deploy-policy.json
|   |-- github-oidc-trust-policy.json
|
|-- lambda/
|   |-- lambda_function.py
|   |-- requirements.txt
|
|-- .gitignore
|-- README.md
```

## System Architecture

```mermaid
flowchart TD
    A[Developer - VS Code] --> B[Git and GitHub Repository]
    B --> C{GitHub Events}
    C -->|Push to main| D[Lambda CI/CD Pipeline]
    C -->|Pull Request| E[CloudFormation CI/CD Pipeline]
    D --> F[Application Testing]
    F --> G[Dependency Installation and Packaging]
    G --> H[GitHub Secrets Authentication]
    H --> I[AWS Lambda Deployment]
    I --> J[Deployment Verification]
    E --> K[GitHub OIDC]
    K --> L[AWS STS and IAM Role]
    L --> M[CloudFormation Validation]
    M --> N[Temporary Infrastructure]
    N --> O[Secure Amazon S3 Bucket]
    O --> P[Automated PR Feedback]
    P --> Q[PR Closed or Merged]
    Q --> R[Automated Stack Cleanup]
    R --> S[Resource Deletion Verification]
```

## 1. Initial Continuous Integration Workflow

The initial GitHub Actions workflow established the foundation for event-driven automation.

The workflow runs on an Ubuntu-hosted runner whenever a push occurs and executes a simple shell command.

This implementation validated GitHub Actions workflow discovery, event triggering, runner execution, job configuration, and step execution.

**Workflow:** [.github/workflows/main.yaml](.github/workflows/main.yaml)

## 2. AWS Lambda CI/CD Pipeline

The Lambda pipeline automatically tests, packages, authenticates, and deploys Python application code to AWS Lambda.

### Workflow Configuration

| Component | Configuration |
|---|---|
| Workflow | Deploy AWS Lambda |
| Trigger | Push to main |
| Path filtering | Lambda source files and deployment workflow |
| Runner | ubuntu-latest |
| Runtime | Python 3.12 |
| Region | us-east-2 |
| Lambda function | my-test-cicd-lambda |
| Architecture | ARM64 |
| Deployment package | ZIP |
| Environment | Development |
| Authentication | GitHub Secrets |

### Lambda Deployment Architecture

```mermaid
flowchart TD
    A[Developer Pushes Code] --> B[GitHub Actions Trigger]
    B --> C[Checkout Repository]
    C --> D[Configure Python 3.12]
    D --> E[Application Functional Test]
    E --> F[Install Dependencies]
    F --> G[Create ZIP Package]
    G --> H[Configure AWS Credentials]
    I[GitHub Secrets] --> H
    H --> J[Update AWS Lambda Function]
    J --> K[Wait for Deployment Completion]
    K --> L[Separate AWS CLI Functional Verification]
```

### Automated Application Testing

The pipeline imports the Lambda handler and validates that it returns a successful HTTP status code.

```python
from lambda_function import lambda_handler

assert lambda_handler({}, None)["statusCode"] == 200
```

This provides a basic pre-deployment functional test.

Additional unit tests and broader test coverage remain future enhancements.

### Application Packaging

Application dependencies are installed into the Lambda source directory using pip.

The workflow then creates a ZIP deployment package while excluding Python cache files.

```bash
pip install -r lambda/requirements.txt -t lambda/

cd lambda
zip -r ../lambda.zip . -x '*__pycache__*' '*.pyc'
```

### Automated Deployment

The pipeline updates the existing Lambda function using the AWS CLI.

```bash
aws lambda update-function-code \
  --function-name my-test-cicd-lambda \
  --zip-file fileb://lambda.zip
```

### Deployment Verification

The workflow waits for the Lambda function update to complete.

```bash
aws lambda wait function-updated \
  --function-name my-test-cicd-lambda
```

Separate AWS CLI invocations were performed to validate the deployed application responses.

### Deployment Results

| Application Version | Workflow Duration | Result |
|---|---|---|
| Version 1.0 | 26 seconds | Successful |
| Version 2.0 | 21 seconds | Successful |

Both application versions were successfully deployed and functionally validated.

Version 2.0 demonstrated continuous deployment without manually uploading application code to AWS.

### Application Response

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

**Workflow:** [.github/workflows/lambda-deploy.yaml](.github/workflows/lambda-deploy.yaml)

**Application:** [lambda/lambda_function.py](lambda/lambda_function.py)

## 3. CloudFormation Infrastructure CI/CD

The CloudFormation pipeline automates infrastructure validation, deployment, verification, pull request feedback, and resource cleanup.

Temporary infrastructure is associated with individual pull requests, allowing infrastructure changes to be tested before integration into the main branch.

### Pull Request Event Configuration

| Event | Purpose |
|---|---|
| opened | Provision and test infrastructure |
| synchronize | Retest updated infrastructure code |
| reopened | Recreate or update the test environment |
| closed | Delete temporary infrastructure |

The workflow targets pull requests against the main branch and applies path filtering to CloudFormation templates and the associated workflow configuration.

Both deployment and cleanup jobs are restricted to pull requests originating from the same repository.

### Infrastructure Lifecycle Architecture

```mermaid
flowchart TD
    A[Pull Request Event] --> B{PR Closed?}
    B -->|No| C[Assume AWS IAM Role via OIDC]
    C --> D[Verify AWS Identity]
    D --> E[Validate CloudFormation Template]
    E --> F[Deploy Temporary Stack]
    F --> G[Verify Stack Resources]
    G --> H[Post Deployment Status Comment]
    B -->|Yes| I[Assume AWS IAM Role via OIDC]
    I --> J[Verify AWS Identity]
    J --> K[Delete Temporary Stack]
    K --> L[Wait for Stack Deletion]
    L --> M[Post Cleanup Status Comment]
```

### Workflow Configuration

| Component | Configuration |
|---|---|
| Authentication | GitHub OIDC |
| IAM role | GitHubActionsCloudFormationRole |
| Region | us-east-2 |
| Runner | ubuntu-latest |
| Job timeout | 30 minutes |
| Stack naming | github-pr-test-PR_NUMBER |
| Concurrency | Pull request-specific |
| Feedback | Automated GitHub PR comments |
| Cleanup trigger | Pull request closed |

### Workflow Permissions

```yaml
permissions:
  contents: read
  id-token: write
  pull-requests: write
```

These permissions enable repository checkout, OIDC token requests, and automated pull request feedback.

### Concurrency Management

```yaml
concurrency:
  group: cloudformation-pr-${{ github.event.pull_request.number }}
  cancel-in-progress: false
```

Concurrency groups prevent simultaneous workflow execution for the same pull request.

Disabling cancellation of in-progress runs reduces the risk of interrupting an active infrastructure operation.

GitHub concurrency does not guarantee execution of every pending run or strict execution ordering.

### Infrastructure Validation

```bash
aws cloudformation validate-template \
  --template-body file://cloudformation/template.yaml
```

Template validation is performed before infrastructure deployment.

### Temporary Infrastructure Deployment

```bash
aws cloudformation deploy \
  --stack-name "$STACK_NAME" \
  --template-file cloudformation/template.yaml \
  --no-fail-on-empty-changeset
```

Each pull request receives a dynamically named CloudFormation stack.

The empty changeset option allows repeated deployments without treating an unchanged template as a deployment failure.

### Resource Verification

```bash
aws cloudformation describe-stack-resources \
  --stack-name "$STACK_NAME"
```

The workflow verifies the resources associated with the deployed CloudFormation stack.

**Workflow:** [.github/workflows/cloudformation-pr.yaml](.github/workflows/cloudformation-pr.yaml)

## 4. Secure Infrastructure as Code

The CloudFormation template provisions an Amazon S3 bucket with explicit security configurations.

### Infrastructure Security Architecture

```mermaid
flowchart TD
    A[GitHub Actions] --> B[AWS CloudFormation]
    B --> C[Amazon S3 Bucket]
    C --> D[AES-256 Encryption]
    C --> E[Bucket Versioning]
    C --> F[Public Access Block]
    F --> G[Block Public ACLs]
    F --> H[Block Public Policies]
    F --> I[Ignore Public ACLs]
    F --> J[Restrict Public Buckets]
```

### Security Configuration

| Control | Implementation |
|---|---|
| Encryption at rest | SSE-S3 using AES-256 |
| Versioning | Enabled |
| BlockPublicAcls | Enabled |
| BlockPublicPolicy | Enabled |
| IgnorePublicAcls | Enabled |
| RestrictPublicBuckets | Enabled |
| Resource naming | Dynamic |
| Infrastructure output | S3 bucket name |

The bucket name is generated dynamically using the CloudFormation stack name, AWS account ID, and AWS region.

```yaml
BucketName: !Sub '${AWS::StackName}-${AWS::AccountId}-${AWS::Region}'
```

This naming strategy reduces naming conflicts between pull request test environments.

### CloudFormation Outputs

The template returns the name of the provisioned S3 bucket.

```yaml
Outputs:
  BucketName:
    Description: Name of the test S3 bucket
    Value: !Ref TestBucket
```

**Infrastructure template:** [cloudformation/template.yaml](cloudformation/template.yaml)

## 5. Federated Authentication with GitHub OIDC

The CloudFormation workflow uses OpenID Connect to authenticate to AWS without storing long-lived AWS access keys for infrastructure deployment.

### Authentication Architecture

```mermaid
flowchart TD
    A[GitHub Actions Runner] --> B[Request OIDC Token]
    B --> C[GitHub OIDC Identity Provider]
    C --> D[AWS STS]
    E[IAM Role Trust Policy] --> D
    D --> F[Temporary AWS Credentials]
    F --> G[Authorized AWS Operations]
    H[IAM Permission Policy] --> G
    I[AWS Organizational Controls] --> G
    G --> J[CloudFormation and Amazon S3]
```

### Authentication Process

1. GitHub Actions requests an OIDC identity token.
2. The AWS credential configuration action presents the token to AWS STS.
3. AWS evaluates the IAM role trust policy.
4. AWS STS issues temporary credentials when the role assumption is authorized.
5. The workflow performs AWS operations permitted by the effective AWS authorization controls.
6. Temporary credentials expire according to the session configuration.

### AWS Identity Verification

```bash
aws sts get-caller-identity
```

Identity verification confirms the AWS principal used by the workflow.

### Authentication Model Comparison

| Feature | Lambda Pipeline | CloudFormation Pipeline |
|---|---|---|
| GitHub Secrets for AWS credentials | Yes | No |
| Stored AWS access keys | Yes | No |
| OIDC federation | No | Yes |
| Temporary AWS credentials | No | Yes |
| IAM role assumption | Not configured | Yes |

The project demonstrates two authentication approaches and the security advantages of federated identity for CI/CD automation.

Migration of the Lambda workflow to OIDC remains a future enhancement.

## 6. Automated Pull Request Feedback

The CloudFormation workflow uses the GitHub Script action to publish deployment and cleanup results directly to pull requests.

The automated comments report:

- Workflow execution status.
- Temporary CloudFormation stack name.
- AWS deployment region.
- Authentication method.
- Deployment or cleanup status.
- Direct workflow execution logs.
- Pull request merge or closure status.

The reporting steps use the `always()` condition to attempt status reporting even when preceding workflow steps fail.

This improves infrastructure visibility and provides developers with feedback without requiring them to inspect AWS resources manually.

Comment publication still depends on workflow execution and appropriate GitHub token permissions.

## 7. Automated Infrastructure Cleanup

Temporary CloudFormation infrastructure is deleted when the associated pull request is closed or merged.

### Cleanup Execution

```yaml
if: |
  github.event.action == 'closed' &&
  github.event.pull_request.head.repo.full_name == github.repository
```

The cleanup job authenticates to AWS using OIDC and verifies its AWS identity before initiating resource deletion.

```bash
aws cloudformation delete-stack \
  --stack-name "$STACK_NAME"

aws cloudformation wait stack-delete-complete \
  --stack-name "$STACK_NAME"
```

The deletion waiter verifies completion of the CloudFormation stack deletion operation.

An automated pull request comment then reports the cleanup outcome.

### Infrastructure Lifecycle Benefits

- Reduces abandoned development infrastructure.
- Minimizes unnecessary AWS resource costs.
- Improves resource lifecycle management.
- Supports repeatable infrastructure testing.
- Reduces manual cleanup requirements.
- Provides traceable deployment and deletion feedback.

### Cleanup Considerations

A versioned S3 bucket must be emptied, including object versions and delete markers, before CloudFormation can successfully delete it.

The temporary test bucket in this project was successfully deleted.

Production implementations should account for populated buckets, failed cleanup operations, missed workflow events, and resource retention requirements.

## 8. Troubleshooting and Engineering Challenges

The implementation involved practical debugging across GitHub Actions, AWS IAM, CloudFormation, and organizational security controls.

### OIDC Authentication

Authentication failures required investigation of OIDC token claims and IAM trust policy configuration.

Diagnostic steps were introduced to identify authentication issues and verify the AWS identity used by the workflow.

### AWS Service Control Policy Restrictions

AWS organizational Service Control Policy restrictions were encountered during implementation.

These restrictions highlighted the distinction between IAM permissions and effective AWS authorization.

An IAM permission policy cannot override an applicable explicit deny in an SCP.

The working configuration was preserved without attempting to bypass organizational security controls.

### Workflow Encoding

Workflow encoding issues were investigated and corrected.

Actionlint was used to validate GitHub Actions workflow syntax and configuration.

### Pull Request Commenting

GitHub token permissions and GitHub Script configuration were reviewed to enable automated pull request status reporting.

### Cleanup Workflow Triggering

The pull request lifecycle was extended to include the closed event.

Conditional job execution was implemented to separate infrastructure testing from infrastructure cleanup.

The completed workflow was tested by merging a pull request and verifying that the associated temporary infrastructure was removed.

### Troubleshooting Summary

| Challenge | Implementation or Resolution |
|---|---|
| OIDC authentication | Token claims diagnostics and trust policy troubleshooting |
| AWS SCP restrictions | Investigation of effective authorization boundaries |
| Workflow encoding | Encoding correction and workflow validation |
| PR commenting | GitHub token permissions and GitHub Script |
| Cleanup triggering | Closed event and conditional job execution |
| Overlapping operations | Pull request-specific concurrency |
| Resource deletion | CloudFormation deletion waiter and AWS CLI verification |

## 9. Testing and Verified Results

| Test | Result |
|---|---|
| Initial GitHub Actions workflow | Successful |
| Lambda version 1.0 deployment | Successful |
| Lambda version 2.0 deployment | Successful |
| Lambda functional verification | Successful |
| CloudFormation template validation | Successful |
| AWS OIDC authentication | Successful |
| Temporary stack deployment | Successful |
| S3 bucket provisioning | Successful |
| Automated pull request commenting | Successful |
| Pull request merge | Successful |
| Automated stack cleanup | Successful |
| S3 bucket deletion verification | Successful |

The CloudFormation test stack reached CREATE_COMPLETE during infrastructure testing.

Following the pull request merge, the cleanup workflow successfully removed the temporary CloudFormation stack and its S3 bucket.

Separate AWS CLI checks were performed to verify resource removal.

## 10. Git Development History

The project was implemented incrementally using Git commits and a feature branch.

| Commit | Implementation |
|---|---|
| ab38996 | Deploy Lambda application version 2.0 |
| 0bd55a7 | Add gitignore for credentials and local artifacts |
| 17c5f37 | Document AWS Lambda CI/CD architecture and implementation |
| 38c2c74 | Add secure S3 CloudFormation template |
| 4368949 | Implement CloudFormation PR testing with AWS OIDC |
| 2fdbfcc | Add OIDC token claims diagnostics |
| b8b36e7 | Implement automated pull request status comments |
| c678ff6 | Fix workflow encoding and validate PR commenting |
| 2d69413 | Implement infrastructure lifecycle deployment and cleanup |
| 9d1d1e5 | Merge completed infrastructure feature branch |

**Completed pull request:** [Pull Request #1](https://github.com/jotega2000/GitHub-Actions-Workflow/pull/1)

## 11. DevSecOps Security Practices

The project incorporates security considerations throughout the application and infrastructure deployment lifecycle.

- Federated AWS authentication for infrastructure deployment.
- Temporary AWS credentials through AWS STS.
- Dedicated IAM deployment identities.
- Restricted GitHub workflow permissions.
- Same-repository pull request restrictions.
- IAM trust policy configuration.
- Explicit S3 encryption and public access controls.
- Credential management using GitHub Secrets.
- Local environment and credential file exclusions.
- AWS identity verification before infrastructure operations.
- Awareness of organizational SCP restrictions.
- Automated temporary resource cleanup.

The implementation is a development environment demonstration and should not be interpreted as a complete production security architecture.

## 12. Engineering Competencies Demonstrated

### Cloud Engineering

- AWS serverless application deployment.
- Cloud infrastructure provisioning.
- Infrastructure lifecycle management.
- AWS resource validation.
- Cloud resource cost awareness.

### DevOps Engineering

- CI/CD pipeline design.
- Event-driven automation.
- Git branching and pull request workflows.
- Automated application testing.
- Deployment packaging and verification.
- Workflow concurrency management.

### DevSecOps

- Identity federation.
- IAM trust relationships.
- Temporary credential management.
- Infrastructure security configuration.
- Credential protection.
- Organizational authorization boundaries.

### Infrastructure as Code

- Declarative infrastructure provisioning.
- CloudFormation template validation.
- Dynamic resource naming.
- Temporary environment provisioning.
- Automated infrastructure cleanup.

### Technical Troubleshooting

- AWS authentication diagnostics.
- Workflow syntax and encoding validation.
- GitHub permission troubleshooting.
- Infrastructure deployment verification.
- Automated cleanup debugging.

## 13. Future Enhancements

- Migrate Lambda deployment authentication to OIDC.
- Expand automated Python unit testing.
- Add infrastructure security scanning using Checkov or cfn-nag.
- Introduce automated dependency vulnerability scanning.
- Implement GitHub branch protection and required status checks.
- Review IAM policies against least-privilege requirements.
- Introduce separate staging and production environments.
- Implement deployment approval gates.
- Introduce Lambda versioning and aliases.
- Implement automated application rollback.
- Integrate Amazon CloudWatch monitoring.
- Add cleanup recovery and scheduled orphaned-resource detection.
- Implement safe cleanup handling for populated S3 buckets.
- Introduce Terraform-based infrastructure provisioning.

## 14. Conclusion

This project demonstrates the integration of application delivery, Infrastructure as Code, identity federation, automated infrastructure testing, and resource lifecycle management within GitHub Actions.

The successful deployment of multiple Lambda application versions and the automated provisioning and deletion of temporary CloudFormation infrastructure demonstrate practical experience with AWS cloud automation and CI/CD engineering.

The project also highlights the importance of security-aware automation, effective authorization, technical troubleshooting, deployment verification, and repeatable infrastructure operations.

## Project Links

- [GitHub Repository](https://github.com/jotega2000/GitHub-Actions-Workflow)
- [GitHub Profile](https://github.com/jotega2000)
- [Lambda Deployment Workflow](.github/workflows/lambda-deploy.yaml)
- [CloudFormation Lifecycle Workflow](.github/workflows/cloudformation-pr.yaml)
- [CloudFormation Infrastructure Template](cloudformation/template.yaml)
- [Completed Pull Request](https://github.com/jotega2000/GitHub-Actions-Workflow/pull/1)
- [GitHub Actions Execution History](https://github.com/jotega2000/GitHub-Actions-Workflow/actions)

## Technical References

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [GitHub OIDC with AWS](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [AWS CloudFormation Documentation](https://docs.aws.amazon.com/cloudformation/)
- [AWS IAM Documentation](https://docs.aws.amazon.com/iam/)
- [Amazon S3 Documentation](https://docs.aws.amazon.com/s3/)
- [AWS Service Control Policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

## Author

**Julius Otega**

Cloud Engineering | Cloud Security | DevOps | DevSecOps

Developed as part of the Soleyman Cloud & AI Engineering Academy.

[GitHub Profile](https://github.com/jotega2000)
