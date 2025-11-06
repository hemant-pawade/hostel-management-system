from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, Date, ForeignKey
from datetime import date
from app.models import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(32), default="VISITOR")
    hashed_password: Mapped[str] = mapped_column(String(255))
    is_active: Mapped[bool] = mapped_column(default=True)
    
    # Additional fields from diagrams
    phone: Mapped[str | None] = mapped_column(String(32))
    hostel_id: Mapped[int | None] = mapped_column(ForeignKey("hostels.id"))
    room_number: Mapped[str | None] = mapped_column(String(32))
    bed_number: Mapped[str | None] = mapped_column(String(32))
    check_in_date: Mapped[date | None] = mapped_column(Date)
    
    # Student-specific fields
    student_id: Mapped[str | None] = mapped_column(String(32))
    hostel_code: Mapped[str | None] = mapped_column(String(32))
    blood_group: Mapped[str | None] = mapped_column(String(8))
    guardian_name: Mapped[str | None] = mapped_column(String(255))
    guardian_phone: Mapped[str | None] = mapped_column(String(32))
    emergency_contact: Mapped[str | None] = mapped_column(String(32))
    date_of_birth: Mapped[date | None] = mapped_column(Date)
    
    # Status
    status: Mapped[str] = mapped_column(String(32), default="ACTIVE")
