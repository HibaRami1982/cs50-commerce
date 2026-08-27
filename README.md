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
