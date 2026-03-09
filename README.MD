# Travel AI Assistant

A conversational AI-based travel assistant that allows users to plan trips, book transportation, cancel bookings, reschedule travel, and submit complaints.  
The application uses FastAPI for the backend API layer, Streamlit for the user interface, and SQLite for database persistence.

---

## Overview

The system simulates a travel assistant capable of handling a complete booking lifecycle.  
Users interact with a chat interface to perform operations such as travel planning, booking confirmation, cancellation, rescheduling, and raising complaints.

All booking-related operations are persisted in a relational database and transport options are dynamically retrieved from the database instead of being hardcoded.

---

## Features

- Trip planning using conversational interaction
- Flight, Bus, and Train booking
- Booking cancellation
- Travel rescheduling
- Complaint management
- Email notifications for booking and cancellation
- Database-backed transport lookup

---

## Technology Stack

Backend Framework  
FastAPI

Frontend Interface  
Streamlit

Database  
SQLite

Programming Language  
Python

Other Components  
SMTP Email integration

---

## Database Design

The system uses three primary tables.

### Bookings

Stores all booking information and booking status.

Fields:
- PNR
- Name
- Email
- Origin
- Destination
- Date
- Mode
- Status (BOOKED, CANCELLED, RESCHEDULED)

### Transports

Stores available travel options.

Fields:
- Type (Flight, Bus, Train)
- Origin
- Destination
- Price

Transport options are fetched dynamically using SQL queries based on origin and destination.

### Complaints

Stores customer complaints associated with a booking.

Fields:
- PNR
- Email
- Message

---

## Project Architecture

The project follows a modular architecture separating business logic, database operations, and tools.

agent module  
Handles conversation flow and intent handling.

db module  
Manages database initialization and schema.

tools module  
Contains functional utilities such as booking, cancellation, complaint handling, and email notifications.

main.py  
FastAPI application entry point.

streamlit_app.py  
User interface for interacting with the assistant.

---

## Challenges Faced

### 1. Managing Booking State in Conversations

The application required maintaining conversation context between multiple user inputs.  
This was addressed by implementing a session-based state management system that stores collected user data until the booking flow is completed.

### 2. Database Locking with SQLite

During concurrent operations, SQLite occasionally raised database lock errors.  
This issue was resolved by adding connection timeouts and ensuring proper database connection handling.

### 3. Dynamic Transport Retrieval

Instead of hardcoding transport options, the system was designed to fetch available transport modes from the database using parameterized SQL queries.  
This improves scalability and allows new transport routes to be added without modifying code.

### 4. Handling Multiple Booking Operations

Managing transitions between booking, cancellation, rescheduling, and complaints required careful intent detection and stage management within the agent logic.

---

## How the System Works

1. The user interacts with the chat interface in Streamlit.
2. Messages are sent to the FastAPI backend.
3. The agent processes the message and determines the user intent.
4. Database operations are performed depending on the action.
5. The response is returned to the user interface.
6. Email notifications are sent for booking confirmations and cancellations.

---

## Running the Project

Install dependencies
pip install -r requirements.txt

Start FastAPI server
uvicorn backend.main:app --reload

Start Streamlit interface
streamlit run streamlit_app.py

The application will then be accessible through the Streamlit interface.

---

## Future Improvements

- Replace SQLite with PostgreSQL for production environments
- Integrate LLM-based trip recommendations
- Add payment gateway integration
- Implement user authentication
