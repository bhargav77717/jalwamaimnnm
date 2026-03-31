# API Contracts & Implementation Guide

## Overview
This document outlines the backend implementation for the jalwagameszone clone application.

## Features to Implement

### 1. Contact Form Submission
- **Endpoint**: `POST /api/contact`
- **Purpose**: Store user contact/feedback submissions
- **Request Body**:
  ```json
  {
    "name": "string",
    "email": "string",
    "message": "string"
  }
  ```
- **Response**: 
  ```json
  {
    "id": "string",
    "name": "string",
    "email": "string",
    "message": "string",
    "created_at": "datetime"
  }
  ```

### 2. Get Contact Submissions
- **Endpoint**: `GET /api/contacts`
- **Purpose**: Retrieve all contact submissions (admin feature)
- **Response**: Array of contact objects

### 3. Page Visit Analytics
- **Endpoint**: `POST /api/analytics/visit`
- **Purpose**: Track page visits
- **Request Body**:
  ```json
  {
    "page": "string",
    "user_agent": "string"
  }
  ```

### 4. Get Analytics
- **Endpoint**: `GET /api/analytics`
- **Purpose**: Get visit statistics
- **Response**: 
  ```json
  {
    "total_visits": "number",
    "recent_visits": []
  }
  ```

## MongoDB Collections

### contacts
```json
{
  "_id": "ObjectId",
  "id": "uuid",
  "name": "string",
  "email": "string",
  "message": "string",
  "created_at": "datetime"
}
```

### analytics
```json
{
  "_id": "ObjectId",
  "id": "uuid",
  "page": "string",
  "user_agent": "string",
  "timestamp": "datetime"
}
```

## Frontend Integration

### Current Mock Data: None (All features will be new additions)

### Integration Points:
1. Add a Contact/Feedback form in footer or as a modal
2. Track page visits on component mount
3. Display success messages using toast notifications

## Implementation Steps:
1. Create MongoDB models in backend
2. Implement API endpoints
3. Add frontend contact form component
4. Integrate API calls in frontend
5. Add toast notifications for user feedback
