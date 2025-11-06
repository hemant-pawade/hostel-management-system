#!/usr/bin/env python3
"""
Fix the preventive maintenance tasks table
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import engine
from sqlalchemy import text

def fix_preventive_table():
    print("Fixing preventive maintenance tasks table...")
    
    with engine.connect() as conn:
        # Check current columns
        try:
            result = conn.execute(text("SELECT column_name FROM information_schema.columns WHERE table_name = 'preventive_maintenance_tasks'"))
            columns = [row[0] for row in result]
            print(f"Current columns: {columns}")
            
            # If assigned_to exists but assigned_to_id doesn't, rename it
            if 'assigned_to' in columns and 'assigned_to_id' not in columns:
                print("Renaming assigned_to to assigned_to_id...")
                conn.execute(text("ALTER TABLE preventive_maintenance_tasks RENAME COLUMN assigned_to TO assigned_to_id"))
                conn.execute(text("ALTER TABLE preventive_maintenance_tasks ALTER COLUMN assigned_to_id TYPE INTEGER USING assigned_to_id::INTEGER"))
                conn.commit()
                print("✅ Column renamed and type changed successfully!")
            elif 'assigned_to_id' in columns:
                print("✅ assigned_to_id column already exists!")
            else:
                print("Adding assigned_to_id column...")
                conn.execute(text("ALTER TABLE preventive_maintenance_tasks ADD COLUMN assigned_to_id INTEGER"))
                conn.commit()
                print("✅ Column added successfully!")
                
        except Exception as e:
            print(f"Error: {e}")
            # If table doesn't exist or other error, try to create it
            print("Attempting to recreate table...")
            try:
                conn.execute(text("DROP TABLE IF EXISTS preventive_maintenance_tasks"))
                conn.commit()
                
                # Import and create the table
                from app.models.preventive_maintenance import PreventiveMaintenanceTask
                PreventiveMaintenanceTask.__table__.create(engine)
                print("✅ Table recreated successfully!")
            except Exception as e2:
                print(f"Failed to recreate table: {e2}")

if __name__ == "__main__":
    fix_preventive_table()