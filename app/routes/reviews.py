from uuid import UUID

from fastapi import APIRouter, HTTPException
from app.core.database import SessionDep
from app.models.reviews import ReviewCreate, ReviewOut, ReviewsOut, ReviewUpdate
from app.services.reviews import reviews_service, ValidationServiceError

router = APIRouter(tags=['Reviews'])

@router.post("/books/{book_id}/reviews", response_model=ReviewsOut)
async def create_review(book_id, payload: ReviewCreate, session: SessionDep):
    try:
        review = reviews_service.create(session, book_id, payload)
    except ValidationServiceError as e:
        raise HTTPException(status_code=422, detail=str(e))
    if review is None:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return review

@router.get('/reviews', response_model=ReviewsOut)
async def list_reviews(session: SessionDep, limit: int = 50, offset: int = 0):
    reviews, count = await reviews_service.list_with_count(session=session, limit=limit, offset=offset)
    return {'data': reviews, 'count': count}

@router.get('/reviews/{review_id}', response_model=ReviewsOut)
async def get_review_by_id(review_id: UUID, session: SessionDep):
    review = await reviews_service.get(session, review_id)
    if review is None:
        raise HTTPException(status_code=404, detail="Отзыв не найден")
    return review

@router.get('/reviews/{book_id}/reviews', response_model=ReviewsOut)
async def list_reviews_by_book_id(book_id: UUID, session: SessionDep, limit: int = 50, offset: int = 0):
    reviews, count = await reviews_service.list_with_count(session=session, limit=limit, offset=offset, book_id=book_id)
    return {'data': reviews, 'count': count}

@router.patch('/reviews/{review_id}', response_model=ReviewsOut)
async def update_review(review_id: UUID, payload: ReviewUpdate, session: SessionDep):
    try:
        review = await reviews_service.update(session, review_id, payload)
    except ValidationServiceError as e:
        raise HTTPException(status_code=422, detail=str(e))
    if review is None:
        raise HTTPException(status_code=404, detail="Отзыв не найден")
    return review

@router.delete('/reviews/{review_id}')
async def delete_review(session: SessionDep, review_id: UUID):
    review = await reviews_service.delete(session, review_id)
    if review is None:
        raise HTTPException(status_code=404, detail="Отзыв не найден")
    return {'status': 'deleted'}