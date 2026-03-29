from fastapi import FastAPI, Depends, HTTPException
import services, schemas, models
from db import get_db, create_tables
from sqlalchemy.orm import Session

app = FastAPI()

@app.get('/books/', response_model=list[schemas.Book])
def get_all_books(db: Session = Depends(get_db)):
    return services.get_books(db)

@app.get('/books/{book_id}', response_model=schemas.Book)
def get_book_by_id(book_id: int, db: Session = Depends(get_db)):
    book_queryset = services.get_book(db, book_id)
    if not book_queryset:
        raise HTTPException(status_code=404, detail="Book not found")
    return book_queryset

@app.post('/books/', response_model=schemas.Book)
def create_new_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return services.create_book(db, book)

@app.put('/books/{book_id}', response_model=schemas.Book)
def update_book_by_id(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    book_queryset = services.update_book(db, book, book_id)
    if not book_queryset:
        raise HTTPException(status_code=404, detail="Book not found")
    return book_queryset

@app.delete('/books/{book_id}', response_model=schemas.Book)
def delete_book_by_id(book_id: int, db: Session = Depends(get_db)):
    delete_entry = services.delete_book(db, book_id)
    if not delete_entry:
        raise HTTPException(status_code=404, detail="Book not found")
    return delete_entry