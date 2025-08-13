from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from dotenv import load_dotenv

from .database import get_db
from .models import Post, Like, User
from .schemas import LikeOut
from .auth import get_current_user

# Load env variables (optional, in case we add config later)
load_dotenv()

router = APIRouter()

@router.post("/{post_id}/like", response_model=LikeOut, status_code=201)
def like_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    post = db.get(Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    like = Like(post_id=post_id, user_id=current_user.id)
    db.add(like)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        # Unique constraint (post_id, user_id) prevents duplicates
        raise HTTPException(
            status_code=409,
            detail="You have already liked this post"
        )

    db.refresh(like)
    return like
