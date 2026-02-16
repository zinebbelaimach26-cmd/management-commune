# Installation and Setup Guide

## System Requirements

- Windows 10/11, macOS, or Linux
- Python 3.7 or higher
- MySQL 5.7 or higher
- 100 MB disk space

## Step 1: Download and Install Python

1. Download Python from https://www.python.org/downloads/
2. During installation, check "Add Python to PATH"
3. Verify installation:
   ```bash
   python --version
   ```

## Step 2: Download and Install MySQL

### Windows
1. Download MySQL Community Server from https://dev.mysql.com/downloads/mysql/
2. Run the installer
3. Choose "Server only" for default installation
4. Following Setup Wizard steps
5. Configure MySQL as a Windows Service

### macOS
```bash
brew install mysql
brew services start mysql
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get install mysql-server
sudo systemctl start mysql
```

## Step 3: Verify MySQL Installation

```bash
mysql --version
```

## Step 4: Clone/Download Project

Download the project folder to your desired location:
```
C:\Users\YourUsername\Downloads\personnel_app
```

## Step 5: Set Up Python Virtual Environment

```bash
# Navigate to project directory
cd C:\Users\YourUsername\Downloads\personnel_app

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

## Step 6: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 7: Configure Database

1. Open MySQL command line or MySQL Workbench
2. Run the setup script:
   ```bash
   python setup.py
   ```

Or manually:
```bash
mysql -u root -p < personnel_db.sql
```

Default test data will be inserted automatically.

## Step 8: Update Database Credentials (if needed)

Edit `app.py` and update:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',  # Change if different
    'database': 'personnel_db'
}
```

## Step 9: Run the Application

```bash
# Make sure virtual environment is activated
python app.py
```

You should see:
```
 * Running on http://localhost:5000
 * Debug mode: on
```

## Step 10: Access the Application

Open your web browser and go to:
```
http://localhost:5000
```

## First Time Login

The application uses demo data by default:

**Sample Employees:**
- John Doe (CIN: A123456)
- Jane Smith (CIN: B765432)
- Marie Dupont (CIN: C987654)

## Troubleshooting

### Error: "Cannot connect to MySQL"
- Verify MySQL is running: `mysql -u root -p`
- Check credentials in `app.py`
- Verify database is created

### Error: "Module not found"
```bash
# Reactivate virtual environment
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Error: "Port 5000 already in use"
- Either close other apps using port 5000
- Or change port in `app.py`: `app.run(port=5001)`

### Error: "Template not found"
- Verify `templates/` folder exists in project root
- Check template file names are correct

## Features Overview

### Dashboard
- View key statistics
- Quick actions panel
- System information

### Employee Management
- Add new employees
- Edit employee details
- Delete employees
- View all employees with filters

### Leave Management
- Create leave requests
- Approve/reject leaves
- Track leave balance
- View leave history

### Assignment Management
- Create new assignments
- Update assignment details
- Track employee transfers
- View assignment history

## Keyboard Shortcuts

- `Ctrl + Shift + K` - Open database connection (when in development)
- `F5` - Refresh page
- `Ctrl + Shift + C` - Clear browser cache

## Windows Firewall

If you can't access the application from another computer:

1. Open Windows Firewall
2. Click "Allow an app through firewall"
3. Add Python.exe or check "Private networks"

## Production Deployment

For production use:

1. Change `debug=False` in `app.py`
2. Use a production WSGI server:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. Set strong `SECRET_KEY` in `app.py`

4. Use environment variables for sensitive data:
   ```bash
   set DB_PASSWORD=your_secure_password
   ```

## Performance Optimization

1. Enable query caching in MySQL
2. Add database indexes on frequently queried columns
3. Use connection pooling
4. Minimize database queries in loops

## Security Best Practices

1. Change default passwords
2. Use HTTPS in production
3. Implement user authentication
4. Validate all inputs
5. Use prepared statements (already implemented)
6. Regular database backups

## Database Backups

### Windows
```bash
mysqldump -u root -p personnel_db > backup.sql
```

### Restore
```bash
mysql -u root -p personnel_db < backup.sql
```

## Uninstallation

1. Delete the project folder
2. Remove virtual environment:
   ```bash
   rmdir /s venv
   ```

3. (Optional) Uninstall Python and MySQL if not needed

## Support

For issues or questions:
1. Check this guide's Troubleshooting section
2. Review application logs
3. Check MySQL error logs
4. Search online for specific error messages

## Next Steps

1. Customize the application for your needs
2. Add more employee services/departments
3. Implement user authentication
4. Set up automated backups
5. Configure email notifications
6. Deploy to a server for team access
