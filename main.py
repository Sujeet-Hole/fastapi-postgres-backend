from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import asynccontextmanager
from typing import List, Optional


class BookCreate(BaseModel):
    title: str
    author: str

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None

class BookResponse(BaseModel):
    id: int
    title: str
    author: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id SERIAL PRIMARY KEY,
            title VARCHAR(200) NOT NULL,
            author VARCHAR(100) NOT NULL
        )
    """)
    conn.commit()
    cur.close()
    conn.close()
    yield

app = FastAPI(
    title="Book Management API",
    description="A simple API to manage books",
    version="1.0.0",
    lifespan=lifespan
)


def get_db():
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="book",
            user="postgres",
            password="sujeet@12"
        )
        return conn
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Book Management API",
        "docs": "/docs",
        "endpoints": {
            "add_book": "POST /add_books",
            "get_books": "GET /show_books",
            "update_book": "PUT /update_book/{id}",
            "delete_book": "DELETE /delete_book/{id}"
        }
    }

@app.post("/add_books", tags=["Books"], response_model=dict)
def add_books(book: BookCreate):
    """Add a new book to the database"""
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO books (title, author) VALUES (%s, %s) RETURNING id",
            (book.title, book.author)
        )
        book_id = cur.fetchone()[0]
        conn.commit()
        cur.close()
        conn.close()
        return {
            "message": "Book added successfully",
            "id": book_id,
            "title": book.title,
            "author": book.author
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding book: {str(e)}")

@app.get("/show_books", tags=["Books"])
def show_books():
    """Get all books from the database"""
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM books ORDER BY id")
        books = cur.fetchall()
        cur.close()
        conn.close()
        return {
            "count": len(books),
            "books": books
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching books: {str(e)}")

@app.get("/books/{book_id}", tags=["Books"])
def get_book(book_id: int):
    """Get a specific book by ID"""
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute("SELECT * FROM books WHERE id = %s", (book_id,))
        book = cur.fetchone()
        cur.close()
        conn.close()
        
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        
        return book
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching book: {str(e)}")

@app.put("/update_book/{book_id}", tags=["Books"])
def update_book(book_id: int, book: BookUpdate):
    """Update a book's details"""
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
      
        cur.execute("SELECT * FROM books WHERE id = %s", (book_id,))
        if not cur.fetchone():
            cur.close()
            conn.close()
            raise HTTPException(status_code=404, detail="Book not found")
        
        updates = []
        values = []
        
        if book.title is not None:
            updates.append("title = %s")
            values.append(book.title)
        
        if book.author is not None:
            updates.append("author = %s")
            values.append(book.author)
        
        if not updates:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        values.append(book_id)
        query = f"UPDATE books SET {', '.join(updates)} WHERE id = %s RETURNING *"
        
        cur.execute(query, values)
        updated_book = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        
        return {
            "message": "Book updated successfully",
            "book": updated_book
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating book: {str(e)}")

@app.delete("/delete_book/{book_id}", tags=["Books"])
def delete_book(book_id: int):
    """Delete a book from the database"""
    try:
        conn = get_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        
        cur.execute("SELECT * FROM books WHERE id = %s", (book_id,))
        book = cur.fetchone()
        
        if not book:
            cur.close()
            conn.close()
            raise HTTPException(status_code=404, detail="Book not found")
        
        
        cur.execute("DELETE FROM books WHERE id = %s", (book_id,))
        conn.commit()
        cur.close()
        conn.close()
        
        return {
            "message": "Book deleted successfully",
            "deleted_book": book
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting book: {str(e)}")