create database personnel_db;
USE personnel_db;

-- Table: employees
CREATE TABLE IF NOT EXISTS employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cin VARCHAR(255) NOT NULL UNIQUE,
    ppr VARCHAR(255) NOT NULL UNIQUE,
    nom VARCHAR(255) NOT NULL,
    prenom VARCHAR(255) NOT NULL,
    dateRecrutement DATE NOT NULL,
    service VARCHAR(255) NOT NULL,
    soldeCongesAnnuel INT NOT NULL DEFAULT 22,
    status VARCHAR(50) DEFAULT 'Actif',
    grade VARCHAR(50) DEFAULT 'Technicien',
    gradeEchelon VARCHAR(50) DEFAULT '5'
);

-- Table: leaves
CREATE TABLE IF NOT EXISTS leaves (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    startDate DATE NOT NULL,
    endDate DATE NOT NULL,
    duration INT DEFAULT NULL,
    leaveType VARCHAR(50) NOT NULL,
    soldeBefore INT DEFAULT NULL,
    soldeAfter INT DEFAULT NULL,
    leaveStatus VARCHAR(50) NOT NULL DEFAULT 'En attente',
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE
);

-- Table: assignments
CREATE TABLE IF NOT EXISTS assignments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    ancienService VARCHAR(255) DEFAULT NULL,
    nouveauService VARCHAR(255) DEFAULT NULL,
    startDate DATE NOT NULL,
    endDate DATE DEFAULT NULL,
    motif TEXT,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE
);

-- Sample data
INSERT INTO employees (cin, ppr, nom, prenom, dateRecrutement, service, status, grade, gradeEchelon) VALUES
('A123456', 'P112233', 'Doe', 'John', '2020-01-15', 'Informatique', 'Actif', 'Ingénieur', '7'),
('B765432', 'P445566', 'Smith', 'Jane', '2021-05-20', 'Marketing', 'Actif', 'Technicien', '5'),
('C987654', 'P778899', 'Dupont', 'Marie', '2019-11-01', 'Ressources Humaines', 'En Congé', 'Manager', '9');

INSERT INTO leaves (employee_id, startDate, endDate, duration, leaveType, leaveStatus) VALUES
(1, '2024-07-20', '2024-07-25', 5, 'Annuel', 'Approuvé'),
(2, '2024-08-01', '2024-08-05', 4, 'Maladie', 'En attente');

INSERT INTO assignments (employee_id, ancienService, nouveauService, startDate, motif) VALUES
(1, 'Informatique', 'Développement', '2024-07-15', 'Promotion'),
(3, 'Ressources Humaines', 'Communication', '2024-07-22', 'Réaffectation');
