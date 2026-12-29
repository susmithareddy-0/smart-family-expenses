from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from backend.models.models import Notification

def create_salary_notification(db: Session, user_id: int, amount, source: str, income_date) -> bool:
    event_key = f"salary:{user_id}:{income_date.strftime('%Y-%m')}:{source}"
    notification = Notification(
        user_id=user_id,
        type="salary",
        message=f"Salary credited: {amount} from {source} on {income_date}",
        event_key=event_key,
    )
    try:
        db.add(notification)
        db.commit()
        return True
    except IntegrityError:
        # Duplicate salary event: safely ignore instead of creating a second alert
        db.rollback()
        return False