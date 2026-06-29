# CodeLens - AI Powered Code Review Platform

## Overview

CodeLens is an AI-powered static code analysis platform built using FastAPI, PostgreSQL, SQLAlchemy, and Groq LLMs. The platform allows developers to upload source code repositories and automatically performs security analysis, code quality assessment, complexity analysis, and AI-powered code reviews.

## Features

* JWT Authentication
* Project Management
* Repository Upload (ZIP/GitHub)
* Source Code Extraction
* Static Security Analysis
* Code Quality Analysis
* Cyclomatic Complexity Analysis
* AI-Powered Code Review using Groq
* Analysis Job Management
* Persistent Report Storage
* RESTful API Architecture

## Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* JWT Authentication
* Groq API
* Pydantic
* Python

## Architecture

User → Project → Repository → Analysis Job → Static Analysis Engine → AI Analysis → Report Storage

## Analysis Modules

### Security Analysis

* SQL Injection Detection
* Command Injection Detection
* Hardcoded Secret Detection
* Dangerous Function Detection

### Quality Analysis

* Large File Detection
* Debug Statement Detection
* Maintainability Checks

### Complexity Analysis

* Cyclomatic Complexity Calculation
* Maintainability Scoring

### AI Analysis

* Security Review
* Performance Review
* Code Improvement Suggestions

## Future Improvements

* Distributed Workers (Celery)
* Redis Task Queue
* WebSocket Progress Updates
* Docker Deployment
* GitHub Repository Cloning
* Multi-language Support
* PDF Report Generation
