from backend.database import SessionLocal
from backend.models.category import Category

db = SessionLocal()

default_categories = [
    "Food & Dining",
    "Transportation",
    "Housing",
    "Utilities",
    "Entertainment",
    "Healthcare",
    "Shopping",
    "Personal Care",
    "Education",
    "Miscellaneous"
]

try:
    for cat_name in default_categories:
        existing_cat = db.query(Category).filter(Category.name == cat_name).first()
        if not existing_cat:
            new_cat = Category(name=cat_name)
            db.add(new_cat)
    db.commit()
    print("Default categories added successfully!")
except Exception as e:
    print(f"Error adding categories: {e}")
finally:
    db.close()
