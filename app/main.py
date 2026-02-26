from fastapi import FastAPI
from app.routes.books import router as book_router
from app.core.settings import settings
from app.routes.reviews import router as review_router

app = FastAPI(title=settings.APP_TITLE)

app.include_router(book_router, prefix=settings.API_PREFIX)
app.include_router(review_router, prefix=settings.API_PREFIX)


