# 🚀 GET STARTED IN 5 MINUTES

## Prerequisites
- Python 3.7+
- MySQL installed and running

## Step 1: Navigate to Project
```bash
cd C:\Users\YourUsername\Downloads\personnel_app
```

## Step 2: Choose Your Method

### **Method A: Fastest (Windows)**
```bash
run.bat
```
✅ Done! Open: http://localhost:5000

### **Method B: Fastest (macOS/Linux)**
```bash
bash run.sh
```
✅ Done! Open: http://localhost:5000

### **Method C: Manual (All Platforms)**
```bash
# Create virtual environment
python -m venv venv

# Activate
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup database
python setup.py

# Run application
python app.py
```
✅ Done! Open: http://localhost:5000

---

## First Time Setup Checklist

- [ ] Python installed (`python --version`)
- [ ] MySQL running
- [ ] Downloaded project to: `c:\Users\...\personnel_app`
- [ ] Run setup script or `python setup.py`
- [ ] No red errors in console
- [ ] Application running on http://localhost:5000

---

## Try These First

1. **View Dashboard**
   - Shows 3 employees, 1 leave, 2 assignments
   
2. **Add Employee**
   - Click "Add Employee" button
   - Fill form → Click Save
   
3. **Create Leave Request**
   - Select employee → Choose dates → Click Save
   
4. **Make Assignment**
   - Select employee → Enter services → Click Save

---

## 📖 Need More Info?

| Topic | File |
|-------|------|
| **Installation Help** | `INSTALL.md` |
| **Complete API Reference** | `QUICK_REFERENCE.md` |
| **Verification Steps** | `VERIFICATION_CHECKLIST.md` |
| **What Changed** | `REFACTORING_SUMMARY.md` |
| **Project Overview** | `PROJECT_OVERVIEW.md` |

---

## 🆘 Common Issues

| Problem | Solution |
|---------|----------|
| "Port 5000 in use" | Close other apps or edit app.py to use port 5001 |
| "Cannot connect to MySQL" | Start MySQL service (Services - MySQL) |
| "Module not found" | Run: `pip install -r requirements.txt` |
| "Template not found" | Verify templates/ folder exists |
| "Blank page" | Press F12, check console for errors |

---

## ✅ Success Indicators

You'll know it's working when:
- ✅ Console shows: "Running on http://localhost:5000"
- ✅ Dashboard loads with 3 employees
- ✅ Statistics cards show numbers
- ✅ Navigation menu appears at top
- ✅ Buttons work without errors

---

## 🎮 Test Features

Try these to verify everything works:

```
Dashboard → ✓ Shows stats
Employees → ✓ Shows table, can add/edit/delete
Leaves → ✓ Can create and approve
Assignments → ✓ Can create and edit
```

---

## 🛑 How to Stop

```bash
Press Ctrl + C in terminal
```

---

## 🎯 That's It!

Your application is ready. Start with the dashboard and explore each section.

For detailed information, check the documentation files listed above.

**Happy using! 🎉**

---

**Questions?** Check the relevant documentation file above.
