#!/usr/bin/env python3
"""
Create all database tables
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import engine
from app.models import Base
from app.models.user import User
from app.models.hostel import Hostel
from app.models.maintenance import MaintenanceRequest, MaintenanceCost, MaintenanceTask, Complaint
from app.models.preventive_maintenance import PreventiveMaintenanceSchedule, PreventiveMaintenanceTask
from app.models.attendance import Attendance
from app.models.leave import LeaveRequest
from app.models.notice import Notice
from app.models.review import Review

def create_all_tables():
    print("Creating all database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ All tables created successfully!")

if __name__ == "__main__":
    create_all_tables()