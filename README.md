# Foodie – Restaurant Digital Menu & Ordering System

Foodie is a full-stack restaurant web application that allows customers to browse a digital menu, place orders and make online payments without creating an account.

Restaurant owners and staff have authenticated dashboards for managing restaurant operations.

## Technology Stack

### Frontend
- React
- JavaScript
- HTML / JSX
- CSS

### Backend
- Python
- Django
- Django REST Framework

### Database
- PostgreSQL
- Psycopg 3

### Payment Gateway
- Razorpay (Test Mode)

### Development Tools
- Visual Studio Code
- Git and GitHub
- pgAdmin 4
- Postman

## Features and Development Progress

### Backend Foundation
- [x] Django project setup
- [x] Python virtual environment
- [x] PostgreSQL database connection
- [x] Environment variable configuration
- [x] Django REST Framework setup
- [x] Modular Django app structure

### Authentication
- [x] Custom Django User model
- [x] Owner and Staff roles
- [x] Django Admin integration
- [ ] Role-based authorization
- [ ] Staff management API
- [ ] Login and logout APIs

### Restaurant Management
- [x] Restaurant table model
- [x] Menu category model
- [x] Dish model
- [x] Django Admin management
- [ ] Restaurant table management API
- [ ] Category management API
- [ ] Dish management API
- [ ] Image upload handling

### Order Management
- [x] Order model
- [x] Order item model
- [x] Historical price snapshots
- [x] Order creation service
- [x] Guest order creation API
- [ ] Secure customer order tracking
- [ ] Order cancellation workflow
- [ ] Staff order management API
- [ ] Order status management

### Payment Management
- [ ] Payment model
- [ ] Razorpay integration
- [ ] Payment signature verification
- [ ] Webhook verification
- [ ] Duplicate payment protection
- [ ] Payment reconciliation

### Frontend
- [ ] React project setup
- [ ] Customer digital menu
- [ ] Shopping cart
- [ ] Guest checkout
- [ ] Payment interface
- [ ] Owner dashboard
- [ ] Staff dashboard

### Security and Quality
- [ ] API rate limiting
- [ ] Input validation
- [ ] Authorization checks
- [ ] Automated tests
- [ ] Security testing
- [ ] Logging and monitoring

### Deployment
- [ ] Production configuration
- [ ] Deployment
- [ ] Domain and HTTPS
- [ ] Backup strategy

## Project Structure

```text
foodie/
├── frontend/
├── backend/
│   ├── apps/
│   │   ├── accounts/
│   │   ├── menu/
│   │   ├── restaurant_tables/
│   │   ├── orders/
│   │   ├── payments/
│   │   └── analytics/
│   ├── config/
│   ├── manage.py
│   └── requirements.txt
├── docs/
├── deployment/
├── .gitignore
└── README.md
```

## Backend Setup

### 1. Clone the repository

```cmd
git clone YOUR_REPOSITORY_URL
cd foodie
```

### 2. Create a virtual environment

```cmd
cd backend
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```cmd
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure your Django secret key and PostgreSQL credentials.

### 5. Create the PostgreSQL database

Create a database named `foodie_db` and configure an application database user.

### 6. Apply database migrations

```cmd
python manage.py migrate
```

Migration files are maintained in Git. Each developer applies them to their own database.

### 7. Create an administrator account

```cmd
python manage.py createsuperuser
```

### 8. Start the development server

```cmd
python manage.py runserver
```

Django Admin:

http://127.0.0.1:8000/admin/

## Current API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/orders/` | Create a guest customer order |

## Important Architecture Decisions

- Customers can order without registration.
- Owner and staff accounts require authentication.
- PostgreSQL is the primary application database.
- Django handles all database operations.
- Order totals are calculated on the backend.
- Order items preserve historical dish names and prices.
- Payment success must be verified by the backend.
- Database migration files are committed to version control.
- Secrets and local environment files are excluded from Git.

## Development Status

Backend foundation, restaurant menu management and initial guest order creation API have been implemented.

Development is ongoing.

## License

To be determined.