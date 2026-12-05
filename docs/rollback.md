# Rollback Instructions

## Application
usecase1-api

## Container
usecase1-ghcr-test

## Deployment Port
8000

## Image Registry
ghcr.io/jagadeesh26-ghub/usecase1-api

## Rollback Scenario
If a newly deployed application version fails,
restore the previous stable Docker image.

## Rollback Steps

1. Identify the previous stable image version.

2. Pull the previous image:

   docker pull ghcr.io/jagadeesh26-ghub/usecase1-api:v1.0.0

3. Stop the current container:

   docker stop usecase1-ghcr-test

4. Remove the current container:

   docker rm usecase1-ghcr-test

5. Deploy the previous stable image:

   docker run -d \
     --name usecase1-ghcr-test \
     -p 8000:8000 \
     ghcr.io/jagadeesh26-ghub/usecase1-api:v1.0.0

6. Verify container health:

   docker inspect --format='{{.State.Health.Status}}' usecase1-ghcr-test

7. Verify the application:

   curl http://localhost:8000/health

## Expected Result

Application status should be healthy.

## Important Notes

- Always retain the previous stable image.
- Do not delete production data during rollback.
- Verify application health after rollback.
- Use the correct previous version tag.
