# Installation Verification Checklist

## Pre-Deployment Checklist

### System Requirements
- [ ] Python 3.7+ installed
- [ ] MySQL 5.7+ installed and running
- [ ] 100MB+ free disk space
- [ ] Administrator access on your computer

### Project Files
- [ ] `app.py` - Main application file
- [ ] `requirements.txt` - Python dependencies
- [ ] `personnel_db.sql` - Database schema
- [ ] `setup.py` - Setup script
- [ ] `run.bat` or `run.sh` - Quick start script
- [ ] `templates/` folder with all HTML files
- [ ] `README.md` - Project documentation
- [ ] `INSTALL.md` - Installation guide

### Template Files
- [ ] `templates/base.html` - Base template with navigation
- [ ] `templates/dashboard.html` - Dashboard page
- [ ] `templates/employees.html` - Employees CRUD
- [ ] `templates/leaves.html` - Leaves management
- [ ] `templates/assignments.html` - Assignments management
- [ ] `templates/404.html` - 404 error page
- [ ] `templates/500.html` - 500 error page

## Installation Verification

### Step 1: Environment Setup
- [ ] Virtual environment created: `venv/` folder exists
- [ ] Virtual environment activated
- [ ] Dependencies installed: `pip list` shows Flask, mysql-connector-python
- [ ] No error messages during installation

### Step 2: Database Verification
- [ ] MySQL service is running
- [ ] Database `personnel_db` created
- [ ] Tables created: employees, leaves, assignments
- [ ] Sample data inserted (3 employees, 2 leaves, 2 assignments)
- [ ] Can connect with: `mysql -u root -p personnel_db`

### Step 3: Application Launch
- [ ] Application starts without errors
- [ ] Console shows: "Running on http://localhost:5000"
- [ ] No red error messages in console
- [ ] Application doesn't crash on startup

### Step 4: Browser Access
- [ ] Can access dashboard at http://localhost:5000
- [ ] Navigation menu appears at top
- [ ] Can see statistics cards
- [ ] Quick actions are visible

## Feature Verification

### Dashboard Page
- [ ] Dashboard loads
- [ ] Shows employee count (should be 3)
- [ ] Shows leave count (should be 1 approved)
- [ ] Shows assignment count (should be 2)
- [ ] Quick action buttons visible
- [ ] Information panel shows system info

### Employees Page
- [ ] Employee list displays
- [ ] Shows 3 sample employees
- [ ] Table columns: CIN, PPR, Nom, Prénom, Service, etc.
- [ ] "Add Employee" button works
- [ ] Form fields appear correctly
- [ ] Edit and Delete buttons visible
- [ ] Status badges display correctly (color-coded)

### Leaves Page
- [ ] Leaves list displays
- [ ] Shows employee leaves with names
- [ ] Status badges show correctly (Approuvé, En attente, etc.)
- [ ] "New Request" button works
- [ ] Employee dropdown populated
- [ ] Approve and Delete buttons visible
- [ ] Approve functionality works

### Assignments Page
- [ ] Assignments list displays
- [ ] Shows transfer details
- [ ] Employee names appear
- [ ] "New Assignment" button works
- [ ] Form validation works
- [ ] Edit and Delete buttons visible

## API Verification

### Test Each Endpoint

#### Employees API
```bash
# GET all employees
curl http://localhost:5000/api/employees

# Should return JSON with employee list
```

#### Leaves API
```bash
# GET all leaves
curl http://localhost:5000/api/leaves

# Should return JSON with leaf list
```

#### Assignments API
```bash
# GET all assignments
curl http://localhost:5000/api/assignments

# Should return JSON with assignment list
```

## Functionality Testing

### Employee Management
- [ ] Add employee - Create new employee with form
- [ ] View employees - List appears updated
- [ ] Edit employee - Click edit, modify, save
- [ ] Delete employee - Confirm deletion works
- [ ] Validation - Try empty fields, should show error

### Leave Management
- [ ] Create leave - Submit form with valid data
- [ ] Approve leave - Change status to Approved
- [ ] Delete leave - Remove leave request
- [ ] Validation - Try invalid dates

### Assignment Management  
- [ ] Create assignment - Submit assignment form
- [ ] Edit assignment - Modify and save
- [ ] Delete assignment - Remove assignment
- [ ] All fields populate correctly

## Performance Testing

- [ ] Page loads in < 2 seconds
- [ ] Forms submit smoothly
- [ ] No console errors (F12 Developer Tools)
- [ ] No lag when switching pages
- [ ] Responsive on mobile (F12 Mobile View)

## Error Handling

### Test Error Pages
- [ ] Navigate to non-existent page: /nonexistent
- [ ] Should show 404 page
- [ ] Homepage link on 404 works
- [ ] Database connection failure shows error

## Responsive Design

- [ ] Desktop view (1920px) - All elements visible
- [ ] Tablet view (768px) - Layout responsive
- [ ] Mobile view (375px) - Functional and readable
- [ ] Navigation menu collapses (if implemented)
- [ ] Forms stack vertically on mobile

## Documentation Review

- [ ] README.md is clear and complete
- [ ] INSTALL.md covers all steps
- [ ] API documentation is accurate
- [ ] Database schema documentation matches reality
- [ ] Quick start section is helpful

## Security Review

- [ ] Database credentials not exposed in templates
- [ ] Error messages don't leak system info
- [ ] SQL injection prevented (using parameterized queries)
- [ ] No sensitive data in logs
- [ ] Form inputs are validated

## Browser Testing

Test in multiple browsers:
- [ ] Google Chrome / Chromium
- [ ] Mozilla Firefox
- [ ] Microsoft Edge
- [ ] Safari (if Mac)
- [ ] Mobile Chrome
- [ ] Mobile Safari

## Final Verification

### Critical Functions
- [ ] Can save new data to database
- [ ] Can retrieve data from database
- [ ] Can update existing records
- [ ] Can delete records
- [ ] All forms work without errors
- [ ] Navigation works smoothly
- [ ] No console JavaScript errors (F12)
- [ ] No database connection errors

### Go-Live Checklist
- [ ] All tests passed
- [ ] Documentation reviewed
- [ ] Database backed up
- [ ] Configuration finalized
- [ ] Error logging working
- [ ] Performance acceptable
- [ ] Team trained on usage
- [ ] Support plan in place

## Post-Launch

- [ ] Monitor application for errors
- [ ] Collect user feedback
- [ ] Keep database backups
- [ ] Monitor performance metrics
- [ ] Plan future enhancements
- [ ] Document any issues found

---

## Troubleshooting Quick Links

| Issue | Solution |
|-------|----------|
| Port 5000 in use | Change port in `app.py` |
| Database connection error | Check MySQL credentials |
| Template not found | Verify templates folder exists |
| Missing dependencies | Run `pip install -r requirements.txt` |
| Blank page | Check browser console (F12) |
| Form not submitting | Check browser console for JS errors |

## Support Contact

For issues during verification:
1. Check INSTALL.md troubleshooting section
2. Review application console output
3. Check MySQL error logs
4. Check browser console (F12 DevTools)

---

**Print this checklist and mark off each item as you complete setup and testing.**

**Target Demo Date**: [Set your date here]
