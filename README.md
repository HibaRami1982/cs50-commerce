# CS50 Commerce

A Django-based e-commerce and auction web application inspired by online auction platforms.

## About

CS50 Commerce is a web application developed as part of Harvard University's CS50 Web Programming with Python and JavaScript course.

The application allows users to create and browse auction listings, place bids, add items to a watchlist, comment on listings, and manage their own listings.

## Features

- User registration and authentication
- Browse active auction listings
- Create new auction listings
- Place bids on active listings
- Automatically track the highest bid
- Close auction listings
- Determine the winner of an auction
- Add and remove listings from a personal watchlist
- Browse listings by category
- Add comments to listings
- View individual listing details
- Responsive user interface
- Django administration support

## Technologies

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- Bootstrap

## Project Structure

```text
cs50-commerce/
│
├── auctions/
│   ├── migrations/
│   ├── static/
│   │   └── auctions/
│   ├── templates/
│   │   └── auctions/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── commerce/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
└── .gitignore
````

## Installation

Clone the repository:

```bash
git clone https://github.com/HibaRami1982/cs50-commerce.git
```

Navigate to the project directory:

```bash
cd cs50-commerce
```

Install Django if necessary:

```bash
pip install django
```

Apply the migrations:

```bash
python manage.py migrate
```

Start the development server:

```bash
python manage.py runserver
```

Open the application in your browser at:

```text
http://127.0.0.1:8000/
```

## How It Works

### Listings

Users can create auction listings by providing information such as a title, description, starting bid, category, and optional image.

### Bidding

Users can place bids on active listings. A bid must meet the requirements defined by the application.

### Watchlist

Users can add interesting listings to their personal watchlist and easily access them later.

### Categories

Listings can be organized and filtered by category, making it easier to discover relevant items.

### Comments

Authenticated users can participate in discussions by adding comments to listings.

### Auction Closing

The listing owner can close an active auction. When an auction is closed, the highest bidder becomes the winner.

## Learning Objectives

This project demonstrates practical experience with:

* Django models and relationships
* Django views and URL routing
* Templates and template inheritance
* User authentication
* Forms and validation
* Database operations
* CRUD functionality
* Static files
* Session-based user interactions
* Building a complete web application

## Course

This project was completed as part of:

**CS50's Web Programming with Python and JavaScript**

by Harvard University.

## Author

**Hiba Rami**

GitHub: [https://github.com/HibaRami1982](https://github.com/HibaRami1982)

