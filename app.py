"""
Personnel Management Application
A Flask application for managing employees, leaves, and assignments
"""

import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import mysql.connector
from mysql.connector import errorcode
from datetime import datetime
import functools

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

# --- Database Configuration ---
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'personnel_db'
}

# --- Database Connection ---
def get_db_connection():
    """
    Get database connection with error handling
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"Database connection error: {err}")
        return None

def close_db_connection(conn):
    """
    Safely close database connection
    """
    if conn and conn.is_connected():
        conn.close()

def execute_query(query, params=None, fetch_one=False, fetch_all=True):
    """
    Execute a database query with error handling
    """
    conn = get_db_connection()
    if not conn:
        return None, "Database unavailable"
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params or ())
        
        if "SELECT" in query.upper():
            result = cursor.fetchone() if fetch_one else cursor.fetchall()
            return result, None
        else:
            conn.commit()
            return {'affected_rows': cursor.rowcount}, None
    except mysql.connector.Error as err:
        return None, str(err)
    finally:
        close_db_connection(conn)

def pass_context(f):
    """
    Decorator to pass common context to templates
    """
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        return f(*args, **kwargs)
    return decorated_function

# --- Routes ---

@app.route('/')
def dashboard():
    """
    Dashboard with statistics
    """
    try:
        # Get statistics
        employee_count, _ = execute_query("SELECT COUNT(*) AS count FROM employees", fetch_one=True)
        leave_count, _ = execute_query("SELECT COUNT(*) AS count FROM leaves WHERE leaveStatus = 'Approuve'", fetch_one=True)
        assignment_count, _ = execute_query("SELECT COUNT(*) AS count FROM assignments", fetch_one=True)
        
        return render_template('dashboard.html',
                               employee_count=employee_count['count'] if employee_count else 0,
                               leave_count=leave_count['count'] if leave_count else 0,
                               assignment_count=assignment_count['count'] if assignment_count else 0,
                               current_page='dashboard')
    except Exception as e:
        return render_template('dashboard.html', 
                               error=f"An error occurred: {str(e)}",
                               current_page='dashboard')

@app.route('/employees')
def employees_page():
    """
    Employees management page
    """
    try:
        employees, error = execute_query("SELECT * FROM employees ORDER BY nom ASC")
        return render_template('employees.html', 
                               employees=employees or [],
                               error=error,
                               current_page='employees')
    except Exception as e:
        return render_template('employees.html', 
                               employees=[],
                               error=f"An error occurred: {str(e)}",
                               current_page='employees')

@app.route('/leaves')
def leaves_page():
    """
    Leaves management page
    """
    try:
        query = """
        SELECT l.*, e.nom, e.prenom 
        FROM leaves l 
        JOIN employees e ON l.employee_id = e.id 
        ORDER BY l.startDate DESC
        """
        leaves, error = execute_query(query)
        employees, _ = execute_query("SELECT id, nom, prenom FROM employees ORDER BY nom ASC")
        return render_template('leaves.html', 
                               leaves=leaves or [],
                               employees=employees or [],
                               error=error,
                               current_page='leaves')
    except Exception as e:
        return render_template('leaves.html', 
                               leaves=[],
                               error=f"An error occurred: {str(e)}",
                               current_page='leaves')

@app.route('/assignments')
def assignments_page():
    """
    Assignments management page
    """
    try:
        query = """
        SELECT a.*, e.nom, e.prenom 
        FROM assignments a 
        JOIN employees e ON a.employee_id = e.id 
        ORDER BY a.startDate DESC
        """
        assignments, error = execute_query(query)
        employees, _ = execute_query("SELECT id, nom, prenom FROM employees ORDER BY nom ASC")
        return render_template('assignments.html', 
                               assignments=assignments or [],
                               employees=employees or [],
                               error=error,
                               current_page='assignments')
    except Exception as e:
        return render_template('assignments.html', 
                               assignments=[],
                               error=f"An error occurred: {str(e)}",
                               current_page='assignments')

# --- API Routes for Employees ---

@app.route('/api/employees', methods=['GET'])
def get_employees():
    """
    Get all employees
    """
    employees, error = execute_query("SELECT * FROM employees ORDER BY nom ASC")
    if error:
        return jsonify({'success': False, 'message': error}), 500
    return jsonify({'success': True, 'data': employees})

@app.route('/api/employees', methods=['POST'])
def add_employee():
    """
    Add a new employee
    """
    data = request.json
    
    # Validation
    required_fields = ['cin', 'ppr', 'nom', 'prenom', 'dateRecrutement', 'service']
    if not all(field in data for field in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    query = """
    INSERT INTO employees (cin, ppr, nom, prenom, dateRecrutement, service, status, grade, gradeEchelon)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    params = (
        data.get('cin'),
        data.get('ppr'),
        data.get('nom'),
        data.get('prenom'),
        data.get('dateRecrutement'),
        data.get('service'),
        data.get('status', 'Actif'),
        data.get('grade', 'Technicien'),
        data.get('gradeEchelon', '5')
    )
    
    result, error = execute_query(query, params)
    
    if error:
        if 'Duplicate entry' in error:
            return jsonify({'success': False, 'message': 'CIN or PPR already exists'}), 400
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Employee added successfully'}), 201

@app.route('/api/employees/<int:employee_id>', methods=['GET'])
def get_employee(employee_id):
    """
    Get a specific employee
    """
    result, error = execute_query(
        "SELECT * FROM employees WHERE id = %s", 
        (employee_id,), 
        fetch_one=True
    )
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    if not result:
        return jsonify({'success': False, 'message': 'Employee not found'}), 404
    
    return jsonify({'success': True, 'data': result})

@app.route('/api/employees/<int:employee_id>', methods=['PUT'])
def update_employee(employee_id):
    """
    Update an employee
    """
    data = request.json
    
    query = """
    UPDATE employees 
    SET cin = %s, ppr = %s, nom = %s, prenom = %s, dateRecrutement = %s, 
        service = %s, status = %s, grade = %s, gradeEchelon = %s
    WHERE id = %s
    """
    
    params = (
        data.get('cin'),
        data.get('ppr'),
        data.get('nom'),
        data.get('prenom'),
        data.get('dateRecrutement'),
        data.get('service'),
        data.get('status', 'Actif'),
        data.get('grade', 'Technicien'),
        data.get('gradeEchelon', '5'),
        employee_id
    )
    
    result, error = execute_query(query, params)
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    if result and result['affected_rows'] == 0:
        return jsonify({'success': False, 'message': 'Employee not found'}), 404
    
    return jsonify({'success': True, 'message': 'Employee updated successfully'})

@app.route('/api/employees/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    """
    Delete an employee
    """
    result, error = execute_query(
        "DELETE FROM employees WHERE id = %s",
        (employee_id,)
    )
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    if result and result['affected_rows'] == 0:
        return jsonify({'success': False, 'message': 'Employee not found'}), 404
    
    return jsonify({'success': True, 'message': 'Employee deleted successfully'})

# --- API Routes for Leaves ---

@app.route('/api/leaves', methods=['GET'])
def get_leaves():
    """
    Get all leaves
    """
    query = """
    SELECT l.*, e.nom, e.prenom, e.soldeCongesAnnuel
    FROM leaves l
    JOIN employees e ON l.employee_id = e.id
    ORDER BY l.startDate DESC
    """
    leaves, error = execute_query(query)
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'data': leaves})

@app.route('/api/leaves', methods=['POST'])
def add_leave():
    """
    Add a new leave request
    """
    data = request.json
    
    required_fields = ['employee_id', 'startDate', 'endDate', 'leaveType']
    if not all(field in data for field in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    # Calculate duration
    start = datetime.strptime(data['startDate'], '%Y-%m-%d')
    end = datetime.strptime(data['endDate'], '%Y-%m-%d')
    duration = (end - start).days + 1
    
    query = """
    INSERT INTO leaves (employee_id, startDate, endDate, duration, leaveType, leaveStatus)
    VALUES (%s, %s, %s, %s, %s, 'En attente')
    """
    
    params = (
        data.get('employee_id'),
        data.get('startDate'),
        data.get('endDate'),
        duration,
        data.get('leaveType')
    )
    
    result, error = execute_query(query, params)
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Leave request added successfully'}), 201

@app.route('/api/leaves/<int:leave_id>', methods=['PUT'])
def update_leave(leave_id):
    """
    Update a leave request
    """
    data = request.json
    
    query = """
    UPDATE leaves
    SET leaveStatus = %s
    WHERE id = %s
    """
    
    result, error = execute_query(query, (data.get('leaveStatus'), leave_id))
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Leave updated successfully'})

@app.route('/api/leaves/<int:leave_id>', methods=['DELETE'])
def delete_leave(leave_id):
    """
    Delete a leave request
    """
    result, error = execute_query("DELETE FROM leaves WHERE id = %s", (leave_id,))
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Leave deleted successfully'})

# --- API Routes for Assignments ---

@app.route('/api/assignments/<int:assignment_id>', methods=['GET'])
def get_assignment(assignment_id):
    """
    Get a specific assignment
    """
    result, error = execute_query(
        "SELECT * FROM assignments WHERE id = %s", 
        (assignment_id,), 
        fetch_one=True
    )
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    if not result:
        return jsonify({'success': False, 'message': 'Assignment not found'}), 404
    
    return jsonify({'success': True, 'data': result})

@app.route('/api/assignments', methods=['POST'])
def add_assignment():
    """
    Add a new assignment
    """
    data = request.json
    
    required_fields = ['employee_id', 'ancienService', 'nouveauService', 'startDate']
    if not all(field in data for field in required_fields):
        return jsonify({'success': False, 'message': 'Missing required fields'}), 400
    
    query = """
    INSERT INTO assignments (employee_id, ancienService, nouveauService, startDate, endDate, motif)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    
    params = (
        data.get('employee_id'),
        data.get('ancienService'),
        data.get('nouveauService'),
        data.get('startDate'),
        data.get('endDate'),
        data.get('motif', '')
    )
    
    result, error = execute_query(query, params)
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Assignment added successfully'}), 201

@app.route('/api/assignments/<int:assignment_id>', methods=['PUT'])
def update_assignment(assignment_id):
    """
    Update an assignment
    """
    data = request.json
    
    query = """
    UPDATE assignments
    SET ancienService = %s, nouveauService = %s, startDate = %s, endDate = %s, motif = %s
    WHERE id = %s
    """
    
    params = (
        data.get('ancienService'),
        data.get('nouveauService'),
        data.get('startDate'),
        data.get('endDate'),
        data.get('motif', ''),
        assignment_id
    )
    
    result, error = execute_query(query, params)
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Assignment updated successfully'})

@app.route('/api/assignments/<int:assignment_id>', methods=['DELETE'])
def delete_assignment(assignment_id):
    """
    Delete an assignment
    """
    result, error = execute_query("DELETE FROM assignments WHERE id = %s", (assignment_id,))
    
    if error:
        return jsonify({'success': False, 'message': error}), 500
    
    return jsonify({'success': True, 'message': 'Assignment deleted successfully'})

# --- Error Handlers ---

@app.errorhandler(404)
def not_found(error):
    """
    Handle 404 errors
    """
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """
    Handle 500 errors
    """
    return render_template('500.html', error=str(error)), 500

# --- Main ---

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
