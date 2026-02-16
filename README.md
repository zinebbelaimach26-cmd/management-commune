# Personnel Management Application

A Flask-based personnel management system for managing employees, leave requests, and work assignments.

## Features

- **Employee Management**: Add, update, delete, and view employee records
- **Leave Management**: Track and approve employee leave requests
- **Assignment Management**: Manage employee transfers and assignments
- **Dashboard**: View key statistics and quick actions
- **Responsive UI**: Works on desktop and mobile devices

## Requirements

- Python 3.7+
- MySQL 5.7+
- Flask 2.3+
- mysql-connector-python 8.1+

## Installation

1. Clone or download the project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create the MySQL database:
   ```bash
   mysql -u root -p < personnel_db.sql
   ```

4. Update database credentials in `app.py`:
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'user': 'your_user',
       'password': 'your_password',
       'database': 'personnel_db'
   }
   ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
personnel_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── personnel_db.sql      # Database schema
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── dashboard.html    # Dashboard page
│   ├── employees.html    # Employees management
│   ├── leaves.html       # Leaves management
│   ├── assignments.html  # Assignments management
│   ├── 404.html          # 404 error page
│   └── 500.html          # 500 error page
└── static/               # Static files (CSS, JS)
    └── css/
```

## API Endpoints

### Employees
- `GET /api/employees` - Get all employees
- `POST /api/employees` - Create new employee
- `GET /api/employees/<id>` - Get specific employee
- `PUT /api/employees/<id>` - Update employee
- `DELETE /api/employees/<id>` - Delete employee

### Leaves
- `GET /api/leaves` - Get all leaves
- `POST /api/leaves` - Create leave request
- `PUT /api/leaves/<id>` - Update leave
- `DELETE /api/leaves/<id>` - Delete leave

### Assignments
- `GET /api/assignments` - Get all assignments
- `POST /api/assignments` - Create assignment
- `PUT /api/assignments/<id>` - Update assignment
- `DELETE /api/assignments/<id>` - Delete assignment

## Database Schema

### Employees Table
- id (AUTO_INCREMENT PRIMARY KEY)
- cin (VARCHAR 255, UNIQUE)
- ppr (VARCHAR 255, UNIQUE)
- nom (VARCHAR 255)
- prenom (VARCHAR 255)
- dateRecrutement (DATE)
- service (VARCHAR 255)
- soldeCongesAnnuel (INT)
- status (VARCHAR 50)
- grade (VARCHAR 50)
- gradeEchelon (VARCHAR 50)

### Leaves Table
- id (AUTO_INCREMENT PRIMARY KEY)
- employee_id (INT, FOREIGN KEY)
- startDate (DATE)
- endDate (DATE)
- duration (INT)
- leaveType (VARCHAR 50)
- soldeBefore (INT)
- soldeAfter (INT)
- leaveStatus (VARCHAR 50)

### Assignments Table
- id (AUTO_INCREMENT PRIMARY KEY)
- employee_id (INT, FOREIGN KEY)
- ancienService (VARCHAR 255)
- nouveauService (VARCHAR 255)
- startDate (DATE)
- endDate (DATE)
- motif (TEXT)

## Troubleshooting

### Database Connection Error
- Verify MySQL is running
- Check database credentials in `app.py`
- Ensure database is created using `personnel_db.sql`

### Port Already in Use
- Change port in `app.py`: `app.run(port=5001)`

### Template Not Found
- Verify templates are in `templates/` folder
- Check template name spelling

## Features to Add

- User authentication and authorization
- Email notifications for leave approvals
- PDF export for reports
- Advanced filtering and search
- Charts and analytics dashboard
- Audit logging

## License

This project is for internal use only.

## Support

For issues or questions, please contact the IT department.
