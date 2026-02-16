# Developer Quick Reference

## Common Commands

### Virtual Environment
```bash
# Create
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Deactivate
deactivate
```

### Dependencies
```bash
# Install
pip install -r requirements.txt

# Update
pip install --upgrade -r requirements.txt

# Check
pip list
```

### Database
```bash
# Create database
python setup.py

# Backup
mysqldump -u root -p personnel_db > backup.sql

# Restore
mysql -u root -p personnel_db < backup.sql

# Connect
mysql -u root -p personnel_db

# View tables
show tables;

# View table structure
describe employees;
```

### Application
```bash
# Run
python app.py

# Run with custom port
# Edit app.py: app.run(port=5001)

# Run in background (Linux/macOS)
python app.py &

# Kill application
Ctrl + C
```

## File Structure

```
personnel_app/
├── app.py                    # Main Flask app
├── setup.py                  # Database setup
├── requirements.txt          # Dependencies
├── personnel_db.sql         # Database schema
├── config.example.py        # Config template
├── run.bat / run.sh         # Quick start
├── README.md                # Documentation
├── INSTALL.md               # Installation guide
├── REFACTORING_SUMMARY.md   # What changed
├── VERIFICATION_CHECKLIST.md # Testing checklist
├── .gitignore              # Git ignore
└── templates/
    ├── base.html           # Base template
    ├── dashboard.html      # Dashboard
    ├── employees.html      # Employees CRUD
    ├── leaves.html         # Leaves management
    ├── assignments.html    # Assignments
    ├── 404.html           # Error page
    └── 500.html           # Error page
```

## API Endpoints Reference

### Employees
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/employees` | Get all employees |
| POST | `/api/employees` | Create employee |
| GET | `/api/employees/<id>` | Get specific employee |
| PUT | `/api/employees/<id>` | Update employee |
| DELETE | `/api/employees/<id>` | Delete employee |

### Leaves
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/leaves` | Get all leaves |
| POST | `/api/leaves` | Create leave request |
| PUT | `/api/leaves/<id>` | Update leave |
| DELETE | `/api/leaves/<id>` | Delete leave |

### Assignments
| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/assignments` | Get all assignments |
| POST | `/api/assignments` | Create assignment |
| GET | `/api/assignments/<id>` | Get specific assignment |
| PUT | `/api/assignments/<id>` | Update assignment |
| DELETE | `/api/assignments/<id>` | Delete assignment |

### Pages
| URL | Purpose |
|-----|---------|
| `/` | Dashboard |
| `/employees` | Employees page |
| `/leaves` | Leaves page |
| `/assignments` | Assignments page |

## Database Schema Quick Reference

### Employees
```sql
SELECT * FROM employees;
-- id, cin, ppr, nom, prenom, dateRecrutement, service, 
-- soldeCongesAnnuel, status, grade, gradeEchelon
```

### Leaves  
```sql
SELECT * FROM leaves;
-- id, employee_id, startDate, endDate, duration, leaveType,
-- soldeBefore, soldeAfter, leaveStatus
```

### Assignments
```sql
SELECT * FROM assignments;
-- id, employee_id, ancienService, nouveauService, startDate,
-- endDate, motif
```

## Common Tasks

### Add Sample Data
```sql
INSERT INTO employees (cin, ppr, nom, prenom, dateRecrutement, service) 
VALUES ('D999999', 'P999999', 'New', 'Employee', '2024-01-01', 'IT');
```

### Query Helpers

#### Get all employees by service
```sql
SELECT * FROM employees WHERE service = 'Informatique';
```

#### Get pending leaves
```sql
SELECT * FROM leaves WHERE leaveStatus = 'En attente';
```

#### Get active assignments
```sql
SELECT * FROM assignments WHERE endDate IS NULL;
```

#### Count employees by status
```sql
SELECT status, COUNT(*) as count FROM employees GROUP BY status;
```

## Debugging

### Enable Debug Mode
In `app.py`:
```python
app.run(debug=True)  # Already enabled
```

### HTML/CSS Issues
1. Open DevTools: F12
2. Go to Elements tab
3. Inspect the element

### JavaScript Issues
1. Open DevTools: F12
2. Go to Console tab
3. Check for red errors

### API Issues
1. Open Network tab in DevTools
2. Make request (click form button)
3. Check response status and body

### Database Issues
1. Check MySQL is running
2. Test connection: `mysql -u root -p`
3. Check query in MySQL Workbench
4. Check database logs

## Testing Endpoints with Curl

```bash
# Get all employees
curl http://localhost:5000/api/employees

# Create employee
curl -X POST http://localhost:5000/api/employees \
  -H "Content-Type: application/json" \
  -d '{"cin":"E123","ppr":"P123","nom":"Test","prenom":"User","dateRecrutement":"2024-01-01","service":"IT"}'

# Get specific employee
curl http://localhost:5000/api/employees/1

# Update employee
curl -X PUT http://localhost:5000/api/employees/1 \
  -H "Content-Type: application/json" \
  -d '{"cin":"E123","ppr":"P123","nom":"Updated","prenom":"Name","dateRecrutement":"2024-01-01","service":"IT"}'

# Delete employee
curl -X DELETE http://localhost:5000/api/employees/1
```

## JavaScript Console Commands

```javascript
// Fetch all employees
fetch('/api/employees')
  .then(r => r.json())
  .then(d => console.log(d))

// View toggle form
document.getElementById('form-section').classList.toggle('hidden')

// Get all forms
document.querySelectorAll('form')

// Get input values
document.getElementById('employee-form').cin.value
```

## Environment Variables

Create `.env` file (not tracked by git):
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=personnel_db
SECRET_KEY=your-secret-key
DEBUG=True
```

Then update `app.py` to use:
```python
import os
from dotenv import load_dotenv

load_dotenv()
DB_CONFIG = {
    'host': os.getenv('DB_HOST'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME')
}
```

## Performance Tips

1. **Index frequently queried columns**
   ```sql
   ALTER TABLE employees ADD INDEX idx_service (service);
   ```

2. **Use LIMIT for large datasets**
   ```sql
   SELECT * FROM employees LIMIT 10 OFFSET 0;
   ```

3. **Cache static files**
   - Set Cache-Control headers in production

4. **Use database connection pooling**
   - Already implemented with error handling

5. **Minimize API calls**
   - Combine related queries

## Security Tips

1. **SQL Injection Prevention**
   - ✅ Using parameterized queries
   - Use `execute(query, params)` always

2. **XSS Prevention**
   - Sanitize user input (already done with Jinja2)
   - Escape output in templates

3. **CSRF Protection**
   - Can add Flask-WTF in future

4. **Password Management**
   - Never commit passwords to git
   - Use environment variables

## Git Workflow

```bash
# Initialize repo
git init

# Add files
git add .

# Commit
git commit -m "Initial commit"

# Check ignore patterns
cat .gitignore
```

## Deployment

### Local Network Access
Change in `app.py`:
```python
app.run(host='0.0.0.0', port=5000)
```

Then access from another computer:
```
http://your-computer-ip:5000
```

### Production with Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### With Nginx Proxy
```nginx
server {
    listen 80;
    server_name example.com;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
    }
}
```

## Useful Resources

- Flask Documentation: https://flask.palletsprojects.com/
- MySQL Documentation: https://dev.mysql.com/doc/
- Tailwind CSS: https://tailwindcss.com/docs
- Font Awesome: https://fontawesome.com/docs
- MDN Web Docs: https://developer.mozilla.org/

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| F12 | Open DevTools |
| Ctrl+Shift+I | Open Inspector |
| Ctrl+Shift+K | Open Console |
| Ctrl+F5 | Hard refresh |
| F5 | Refresh page |

## Quick Fixes

### Application won't start
```bash
# Check if port is in use
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows
```

### Database locked
```sql
-- Kill connections
SHOW PROCESSLIST;
KILL <process_id>;
```

### Delete all data and restart
```sql
DELETE FROM assignments;
DELETE FROM leaves;
DELETE FROM employees;
-- Then run setup again
```

---

**Keep this guide handy for quick reference!**
