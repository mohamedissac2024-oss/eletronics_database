from .database import SessionLocal, engine, Base
from . import models

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(models.Electronic).count() == 0:
            items = [
                models.Electronic(name="HP Laptop", category="Laptop", description="HP 15-inch", price=55000, quantity=10),
                models.Electronic(name="Samsung Galaxy S", category="Mobile", description="Android phone", price=30000, quantity=20),
                models.Electronic(name="Sandisk 32GB", category="Storage", description="USB flash drive", price=1200, quantity=50),
                models.Electronic(name="Mechanical Keyboard", category="Keypad", description="RGB keyboard", price=8000, quantity=15),
            ]
            db.add_all(items)
            db.commit()
            print("Seeded initial data.")
        else:
            print("Data already present, skipping seed.")
    finally:
        db.close()

if __name__ == "__main__":
    seed()
