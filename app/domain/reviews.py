from dataclasses import dataclass
from uuid import UUID

class DomainError(ValueError):
    pass

@dataclass(frozen=True)
class Review:
    id: UUID | None
    book_id: UUID
    rating: int
    text: str | None

    def __post_init__(self) -> None:
        if not 1 <= self.rating <= 5:
            raise DomainError('Рейтинг должен быть от 1 до 5 включительно')
        if self.text is not None:
            text = self.text.strip()
            if not text:
                object.__setattr__(self, 'text', None)
            elif len(text) > 2000:
                raise DomainError('Длина отзыва не должна превышать 2000 символов')
            else:
                object.__setattr__(self, 'text', text)