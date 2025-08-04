# Django Quotes Management Application

This project is a comprehensive web application built with 
the Django framework for managing and sharing quotes. 
It provides a full set of features for user authentication, 
data management (authors, quotes, and tags), and dynamic content display. 
The application is designed to be deployed with a PostgreSQL database using Docker 
and utilizes Poetry for dependency management.

## Key Features

1.  Secure User Authentication:
    -   Users can register, log in, and log out.
    -   Secure password reset functionality is available.

2.  Quote and Author Management:
    -   Authenticated users have the ability to add new authors and quotes.
    -   Each quote is linked to an author.

3.  Public Content Access:
    -   All quotes and author profile pages are publicly accessible without user authentication.

4.  Advanced Browsing and Search:
    -   Tag-based search: Clicking on a tag displays all quotes associated with that tag.
    -   Top Tags: A "Top Ten tags" block dynamically displays the most popular tags.
    -   Pagination: The quotes list is paginated with "next" and "previous" buttons for easy navigation.

5.  Data Management and Scraping:
    -   The application is integrated with a custom Django management command 
    to scrape quote and author data from an external source and load it directly into the PostgreSQL database.

6.  Technology Stack:
    -   Backend: Django, Python 3.12+
    -   Database: PostgreSQL (via Docker)
    -   Dependencies: Managed with Poetry
    -   Frontend: Bootstrap for a responsive and clean user interface

## Project Structure

├── .gitignore             # Specifies intentionally untracked files to ignore
├── poetry.lock            # Poetry dependency lock file
├── pyproject.toml         # Poetry project configuration file
├── docker-compose.yml     # Defines the PostgreSQL service
├── media/                 # Storage for user-uploaded files (e.g., avatars)
│
├── hwpw10/                # Main Django project directory
│   ├── settings.py        # Core project settings
│   ├── urls.py            # Main URL dispatcher
│   └── ...
│
├── quotes/                # Django app for core quote functionality
│   ├── admin.py           # Custom admin configurations
│   ├── models.py          # Database models (Author, Quote, Tag)
│   ├── urls.py            # URL patterns for the quotes app
│   ├── views.py           # Views and business logic
│   ├── templates/         # HTML templates for quotes
│   └── management/        # Custom management commands
│       └── commands/
│           └── scrape_and_load.py # The scraping command
│
├── users/                 # Django app for user management
│   ├── forms.py           # Custom forms for registration and profile
│   ├── urls.py            # URL patterns for user views
│   ├── views.py           # Views for registration, login, etc.
│   └── templates/         # HTML templates for user-related pages
│
├── templates/             # Root templates for shared layouts and auth
│   └── registration/      # Templates for password reset
│
└── manage.py              # Django's command-line utility for administrative tasks


## Setup and Installation

### Prerequisites

* Python 3.12 or newer
* Poetry for dependency management
* Docker and Docker Compose

### Getting Started

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd HWPW10
    ```

2.  **Start the PostgreSQL database with Docker:**
    ```bash
    docker-compose up -d
    ```

3.  **Install project dependencies:**
    ```bash
    poetry install
    ```

4.  **Run migrations:**
    ```bash
    poetry run python manage.py migrate
    ```

5.  **Create a superuser (optional, for admin access):**
    ```bash
    poetry run python manage.py createsuperuser
    ```

6.  **Run the development server:**
    ```bash
    poetry run python manage.py runserver
    ```
    The application will be available at `http://127.0.0.1:8000/`.
