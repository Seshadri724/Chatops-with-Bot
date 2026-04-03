#!/bin/bash

# Check if app name is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <app_name>"
    exit 1
fi

APP_NAME=$1

# Simulate deployment steps
echo "Starting deployment for $APP_NAME..."
sleep 2

echo "Validating configuration for $APP_NAME..."
sleep 2

echo "Pulling latest Docker image for $APP_NAME..."
sleep 2

echo "Running unit tests for $APP_NAME..."
sleep 2

echo "Tests passed!"
sleep 2

echo "Deploying to Kubernetes cluster..."
sleep 3

echo "Health check: Passed"
echo "Deployment of $APP_NAME completed successfully."

exit 0
