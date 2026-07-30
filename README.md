# Smart Cloud Cost Saver

This project automates EC2 instance management using AWS.

## Features
- Auto start EC2 at 10 AM
- CPU monitoring every 10 minutes
- Auto stop when idle
- Scheduled stop at 8 PM
- SNS alerts

## Tech Stack
- AWS EC2
- AWS Lambda
- EventBridge
- CloudWatch
- SNS


## Architecture

EventBridge → Lambda → EC2  
                    ↓  
                   SNS  

## Workflow

- EC2 starts at 10 AM  
- CPU checked every 10 min  
- If idle → stopped  
- Forced stop at 8 PM  