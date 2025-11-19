from database import SessionLocal, engine, Base
from models import Teacher
from utils import hash_password, geocode_address

def seed_database():
    """Seed the database with sample teacher data"""
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Check if data already exists
    if db.query(Teacher).count() > 0:
        print("Database already has data. Skipping seed.")
        db.close()
        return
    
    sample_teachers = [
        {
            "full_name": "Sarah Johnson",
            "email": "sarah.johnson@example.com",
            "password": "password123",
            "phone_number": "+1-555-0101",
            "subjects": "Mathematics, Physics",
            "years_experience": 8,
            "address_street": "123 Oak Street",
            "address_city": "San Francisco",
            "address_state": "California",
            "address_country": "USA",
            "address_zip": "94102"
        },
        {
            "full_name": "Michael Chen",
            "email": "michael.chen@example.com",
            "password": "password123",
            "phone_number": "+1-555-0102",
            "subjects": "English, Literature",
            "years_experience": 5,
            "address_street": "456 Maple Avenue",
            "address_city": "New York",
            "address_state": "New York",
            "address_country": "USA",
            "address_zip": "10001"
        },
        {
            "full_name": "Emily Rodriguez",
            "email": "emily.rodriguez@example.com",
            "password": "password123",
            "phone_number": "+1-555-0103",
            "subjects": "Chemistry, Biology",
            "years_experience": 12,
            "address_street": "789 Pine Road",
            "address_city": "Austin",
            "address_state": "Texas",
            "address_country": "USA",
            "address_zip": "78701"
        },
        {
            "full_name": "David Kim",
            "email": "david.kim@example.com",
            "password": "password123",
            "phone_number": "+1-555-0104",
            "subjects": "Computer Science, Mathematics",
            "years_experience": 6,
            "address_street": "321 Elm Street",
            "address_city": "Seattle",
            "address_state": "Washington",
            "address_country": "USA",
            "address_zip": "98101"
        },
        {
            "full_name": "Lisa Patel",
            "email": "lisa.patel@example.com",
            "password": "password123",
            "phone_number": "+1-555-0105",
            "subjects": "History, Social Studies",
            "years_experience": 10,
            "address_street": "654 Birch Lane",
            "address_city": "Boston",
            "address_state": "Massachusetts",
            "address_country": "USA",
            "address_zip": "02101"
        }
    ]
    
    for teacher_data in sample_teachers:
        password = teacher_data.pop("password")
        password_hash = hash_password(password)
        
        full_address = f"{teacher_data['address_street']}, {teacher_data['address_city']}, {teacher_data['address_state']}, {teacher_data['address_country']} {teacher_data['address_zip']}"
        latitude, longitude = geocode_address(full_address)
        
        teacher = Teacher(
            **teacher_data,
            password_hash=password_hash,
            latitude=latitude,
            longitude=longitude
        )
        db.add(teacher)
    
    db.commit()
    print(f"Successfully seeded {len(sample_teachers)} teachers")
    db.close()

if __name__ == "__main__":
    seed_database()
