"""
Seed the local SQLite database with a demo user for manual/Postman testing.

Run with:
    python -m scripts.seed_db
"""
from personal_finance_manager.database import SessionLocal, Base, engine
from personal_finance_manager.models import User
from personal_finance_manager.services.auth_service import get_password_hash


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.username == "demo").first()
        if existing:
            print("Demo user already exists (username: demo)")
            return
        demo_user = User(
            username="demo",
            email="demo@example.com",
            name="Demo User",
            hashed_password=get_password_hash("demo1234"),
        )
        db.add(demo_user)
        db.commit()
        print("Created demo user -> username: demo | password: demo1234")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
