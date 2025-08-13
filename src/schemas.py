from datetime import datetime
from typing import Optional, ClassVar
from pydantic import BaseModel, Field, ConfigDict

# --------- Auth Schemas ---------
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6, max_length=128)


class UserOut(BaseModel):
    model_config: ClassVar = ConfigDict(from_attributes=True)

    id: int
    username: str
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# --------- Post Schemas ---------
class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    content: Optional[str] = Field(default=None, min_length=1)


class PostOut(BaseModel):
    model_config: ClassVar = ConfigDict(from_attributes=True)

    id: int
    title: str
    content: str
    author_id: int
    created_at: datetime
    updated_at: datetime
    likes_count: int
    comments_count: int


# --------- Comment Schemas ---------
class CommentCreate(BaseModel):
    content: str = Field(min_length=1)


class CommentOut(BaseModel):
    model_config: ClassVar = ConfigDict(from_attributes=True)

    id: int
    content: str
    post_id: int
    user_id: int
    created_at: datetime


# --------- Like Schema ---------
class LikeOut(BaseModel):
    model_config: ClassVar = ConfigDict(from_attributes=True)

    id: int
    post_id: int
    user_id: int
    created_at: datetime
