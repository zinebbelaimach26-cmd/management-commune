#!/usr/bin/env python
"""
Setup script for Personnel Management Application
Performs initial database setup and creates necessary directories
"""

import os
import sys
import mysql.connector
from mysql.connector import errorcode

def setup_database():
    """
    Create database and tables
    """
    try:
        # Read SQL file
        sql_file = os.path.join(os.path.dirname(__file__), 'personnel_db.sql')
        
        if not os.path.exists(sql_file):
            print(f"Error: {sql_file} not found!")
            return False
        
        with open(sql_file, 'r', encoding='utf-8') as f:
            sql_content = f.read()
        
        # Connect to MySQL
        print("Connecting to MySQL...")
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='265059@2006'
        )
        
        cursor = conn.cursor()
        
        # Execute SQL
        print("Creating database and tables...")
        for statement in sql_content.split(';'):
            statement = statement.strip()
            if statement:
                try:
                    cursor.execute(statement)
                except mysql.connector.Error as err:
                    if err.errno == errorcode.ER_DB_CREATE_EXISTS:
                        print(f"Warning: {err.msg}")
                    else:
                        raise
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("✓ Database setup completed successfully!")
        return True
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return False

def create_directories():
    """
    Create necessary directories
    """
    try:
        dirs = [
            os.path.join(os.path.dirname(__file__), 'static', 'uploads'),
            os.path.join(os.path.dirname(__file__), 'logs')
        ]
        
        for dir_path in dirs:
            os.makedirs(dir_path, exist_ok=True)
            print(f"✓ Created/verified directory: {dir_path}")
        
        return True
    except Exception as e:
        print(f"Error creating directories: {e}")
        return False

def main():
    """
    Main setup function
    """
    print("=" * 50)
    print("Personnel Management Application Setup")
    print("=" * 50)
    print()
    
    # Create directories
    print("Step 1: Creating directories...")
    if not create_directories():
        print("Failed to create directories")
        sys.exit(1)
    print()
    
    # Setup database
    print("Step 2: Setting up database...")
    if not setup_database():
        print("Failed to setup database")
        sys.exit(1)
    print()
    
    print("=" * 50)
    print("Setup completed successfully!")
    print("=" * 50)
    print()
    print("Next steps:")
    print("1. Update database credentials in app.py if needed")
    print("2. Run: python app.py")
    print("3. Open: http://localhost:5000")
    print()

if __name__ == '__main__':
    main()
