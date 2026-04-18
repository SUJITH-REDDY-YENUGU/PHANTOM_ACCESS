
# PhantomAccess API

PhantomAccess is a secure, temporary link-sharing backend built with FastAPI.  
It allows users to create links that expire after a certain time or number of accesses, with optional password protection and rate limiting.

---

## Features

- Create secure shareable links using tokens
- Expiration based on time
- Access limited by number of views
- Optional password protection (hashed using bcrypt)
- Automatic deletion after expiry or max usage
- Rate limiting to prevent abuse
- Input validation using Pydantic
- SQLite database (lightweight and easy to deploy)

---

## Tech Stack

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Passlib (bcrypt)
- SlowAPI (rate limiting)
- Uvicorn

---

## Project Structure

```

phantom_access/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── utils.py
│   ├── limiter.py
│   └── routes/
│       └── link.py
│
├── requirements.txt
└── README.md

```

---

## Installation

1. Clone the repository

```

git clone [https://github.com/your-username/phantom_access.git](https://github.com/your-username/phantom_access.git)
cd phantom_access

```

2. Create virtual environment

```

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

```

3. Install dependencies

```

pip install -r requirements.txt

```

---

## Running the Application

```

uvicorn app.main:app --reload

```

Open browser:

```

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

```

---

## API Endpoints

### Create Link

POST /link/create

Request body:
```

{
"content": "secret message",
"expires_in_minutes": 10,
"max_views": 3,
"password": "optional"
}

```

---

### Access Link

GET /link/access/{token}

Optional query param:
```

?password=yourpassword

```

---

## Security Features

- Tokens generated using secure random methods
- Passwords stored as hashed values (bcrypt)
- Rate limiting applied per IP
- Automatic cleanup of expired or fully used links
- Input validation on all requests

---

## Notes

- Designed for learning and demonstration purposes
- Suitable for deployment on lightweight platforms like Hugging Face Spaces
- Not intended for production without further enhancements

---

## Future Improvements

- JWT authentication for user accounts
- Logging and analytics (IP tracking, access logs)
- File upload support
- Redis-based rate limiting
- Background cleanup jobs

---

## License

This project is open source and available under the MIT License.
```

