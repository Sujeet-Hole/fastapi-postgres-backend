# Book Management API

A RESTful API built with FastAPI and PostgreSQL for managing a book collection.

## Features

- Add new books
- View all books
- Update book details
- Delete books
- Input validation
- Error handling

## Tech Stack

- Backend: FastAPI (Python)
- Database: PostgreSQL
- ORM: psycopg2

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/book-management-api.git
cd book-management-api
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create PostgreSQL database:
```sql
CREATE DATABASE bookdb;
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200),
    author VARCHAR(100)
);
```

4. Run the application:
```bash
uvicorn main:app --reload
```

5. Visit: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| POST | `/add_books` | Add a new book |
| GET | `/show_books` | Get all books |
| GET | `/books/{id}` | Get a specific book |
| PUT | `/update_book/{id}` | Update a book |
| DELETE | `/delete_book/{id}` | Delete a book |

## Example Usage

### Add a Book
```bash
curl -X POST "http://localhost:8000/add_books" \
  -H "Content-Type: application/json" \
  -d '{"title": "Python Programming", "author": "John Doe"}'
```

### Get All Books
```bash
curl -X GET "http://localhost:8000/show_books"
```

### Update a Book
```bash
curl -X PUT "http://localhost:8000/update_book/1" \
  -H "Content-Type: application/json" \
  -d '{"title": "Advanced Python", "author": "Jane Doe"}'
```

### Delete a Book
```bash
curl -X DELETE "http://localhost:8000/delete_book/1"
```

## Contributing

Pull requests are welcome.

## License

MIT License