# Project Name: Darb Website

## Overview

Darb is a taxi booking web application developed using Python, Django, and PostgreSQL. It allows customers to book rides, drivers to manage trip requests, and admins to have full control over the platform, including managing users, drivers, bookings, and driver approvals.

## Technologies Used
- Python
- Django
- PostgreSQL
- HTML
- CSS
- JavaScript
- Leaflet
- OpenStreetMap


## Features
- User registration, login, and logout.
- Role-based authentication and authorization.
- Separate dashboards for customers, drivers, and admins.
- Driver registration and admin approval system.
- Customer and driver profile management.
- Driver availability and working hours management.
- Viewing available drivers.
- Creating, updating, and cancelling bookings.
- Interactive map for selecting pickup and destination locations.
- Automatic distance and estimated price calculation.
- Booking date and time validation.
- Prevention of duplicate bookings for the same driver and time.
- Accepting, rejecting, cancelling, and completing trips.
- Automatic expiration of unanswered booking requests when relevant pages are accessed.
- Viewing upcoming trips and trip history.
- Adding, editing, and deleting driver ratings.
- Displaying average driver ratings and total ratings.
- Admin management of users, drivers, and bookings.



## Getting Started

### Prerequisites

Install:

- python
- postgres


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hajar01234/Darb.git
cd Dard
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=your-database-name
DB_PASSWORD=your-database-password
```


### 4. Start the development server

```bash
python manage.py runserver
```



## Database Models

### 1. CustomUser Model

| Field | Type | Rules |
|---|---|---|
| role | CharField | max_length=20, choices=[Admin, Driver, Customer], default=Customer |
| username | CharField | Inherited from AbstractUser, unique |
| password | CharField | Inherited from AbstractUser, hashed |
| email | EmailField | Inherited from AbstractUser |
| first_name | CharField | Inherited from AbstractUser |
| last_name | CharField | Inherited from AbstractUser |

### 2. Driver Model

| Field | Type | Rules |
|---|---|---|
| user | OneToOneField | References CustomUser, on_delete=CASCADE |
| name | CharField | max_length=80 |
| phone | CharField | max_length=80 |
| car_model | CharField | max_length=80 |
| car_number | CharField | max_length=80 |
| availability | BooleanField | default=False |
| is_approved | BooleanField | default=False |
| available_from | TimeField | null=True |
| available_to | TimeField | null=True |


### 3. Booking Model

| Field | Type | Rules |
|---|---|---|
| user | ForeignKey | References CustomUser, on_delete=CASCADE |
| driver | ForeignKey | References Driver, on_delete=CASCADE |
| pickup_location | CharField | max_length=200 |
| pickup_latitude | FloatField | Required |
| pickup_longitude | FloatField | Required |
| destination | CharField | max_length=200 |
| destination_latitude | FloatField | Required |
| destination_longitude | FloatField | Required |
| distance | DecimalField | max_digits=6, decimal_places=2 |
| date | DateField | Required |
| time | TimeField | Required |
| price | DecimalField | max_digits=6, decimal_places=3 |
| status | CharField | max_length=20, choices=[Pending, Confirmed, Completed, Cancelled, Expired], default=Pending |
| rating | IntegerField | null=True, minimum=1, maximum=5 |

**Model Rules:**
- db_table = 'booking'
- ordering = ['-date', '-time']
- rating must be between 1 and 5.

## User Stories
### Customer

1. As a customer, I want to create an account and log in, so that I can access the platform and book trips.

2. As a customer, I want to view available drivers and their ratings, so that I can choose a suitable driver.

3. As a customer, I want to select my pickup and destination locations on an interactive map, so that I can book my trip easily.

4. As a customer, I want to view the estimated distance and price before booking, so that I can plan my travel expenses.

5. As a customer, I want to update my pending bookings, so that I can change my trip details when needed.

6. As a customer, I want to cancel my bookings before the scheduled time, so that I can manage changes to my plans.

7. As a customer, I want to view my upcoming trips and trip history, so that I can keep track of my bookings.

8. As a customer, I want to add, edit, and delete my driver ratings after completed trips, so that I can share and manage my feedback.

### Driver

9. As a driver, I want to register and submit my personal and vehicle information, so that I can request approval to join the platform.

10. As a driver, I want to manage my availability and working hours, so that I can receive bookings according to my schedule.

11. As a driver, I want to accept or reject booking requests, so that I can manage my trips.

12. As a driver, I want to complete or cancel confirmed trips, so that I can keep my booking status up to date.

13. As a driver, I want to view my average rating and total number of ratings, so that I can evaluate my performance.

### Admin

14. As an admin, I want to approve driver accounts, so that only approved drivers can provide services on the platform.

15. As an admin, I want to manage users, drivers, and bookings, so that I can maintain control over the platform.



## Entity Relationships

![ERD_darb](image.png)

