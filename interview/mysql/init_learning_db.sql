-- =====================================================================
-- MySQL Master Curriculum Database (course_db)
-- Designed for complete hands-on practice across all 8 phases
-- Character Set: utf8mb4 | Collation: utf8mb4_0900_ai_ci | Engine: InnoDB
-- =====================================================================

DROP DATABASE IF EXISTS course_db;
CREATE DATABASE course_db 
  DEFAULT CHARACTER SET utf8mb4 
  DEFAULT COLLATE utf8mb4_0900_ai_ci;

USE course_db;

-- =====================================================================
-- 1. Table Definitions
-- =====================================================================

-- 1.1 Departments
CREATE TABLE departments (
    dept_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    dept_name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(100) NOT NULL,
    budget DECIMAL(12, 2) NOT NULL DEFAULT 0.00,
    is_active BIT(1) DEFAULT b'1',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 1.2 Employees
CREATE TABLE employees (
    emp_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    full_name VARCHAR(101) GENERATED ALWAYS AS (CONCAT(first_name, ' ', last_name)) VIRTUAL,
    email VARCHAR(100) NOT NULL UNIQUE,
    hire_date DATE NOT NULL,
    job_title VARCHAR(100) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    commission_pct DECIMAL(4, 2) NULL,
    dept_id INT UNSIGNED NULL,
    manager_id INT UNSIGNED NULL,
    skills SET('SQL', 'Python', 'Docker', 'Machine Learning', 'Linux', 'AWS') DEFAULT 'SQL',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_emp_dept FOREIGN KEY (dept_id) REFERENCES departments (dept_id) ON DELETE SET NULL,
    CONSTRAINT fk_emp_mgr FOREIGN KEY (manager_id) REFERENCES employees (emp_id) ON DELETE SET NULL,
    CONSTRAINT chk_salary CHECK (salary > 0),
    INDEX idx_dept_salary (dept_id, salary),
    INDEX idx_manager_id (manager_id)
) ENGINE=InnoDB;

-- 1.3 Projects
CREATE TABLE projects (
    project_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    project_name VARCHAR(150) NOT NULL,
    description TEXT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NULL,
    budget DECIMAL(12, 2) NOT NULL,
    status ENUM('Planning', 'Active', 'Completed', 'On Hold') DEFAULT 'Planning',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_proj_dates CHECK (end_date IS NULL OR end_date >= start_date),
    FULLTEXT INDEX ft_proj_desc (project_name, description)
) ENGINE=InnoDB;

-- 1.4 Employee Projects (Junction Table)
CREATE TABLE employee_projects (
    emp_id INT UNSIGNED NOT NULL,
    project_id INT UNSIGNED NOT NULL,
    role VARCHAR(50) NOT NULL DEFAULT 'Contributor',
    hours_allocated INT UNSIGNED NOT NULL DEFAULT 0,
    performance_rating TINYINT UNSIGNED NULL,
    assigned_date DATE NOT NULL,
    PRIMARY KEY (emp_id, project_id),
    CONSTRAINT fk_ep_emp FOREIGN KEY (emp_id) REFERENCES employees (emp_id) ON DELETE CASCADE,
    CONSTRAINT fk_ep_project FOREIGN KEY (project_id) REFERENCES projects (project_id) ON DELETE CASCADE,
    CONSTRAINT chk_rating CHECK (performance_rating IS NULL OR performance_rating BETWEEN 1 AND 5)
) ENGINE=InnoDB;

-- 1.5 Orders
CREATE TABLE orders (
    order_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    order_date DATE NOT NULL,
    total_amount DECIMAL(10, 2) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'Completed',
    order_details JSON NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_order_date (order_date)
) ENGINE=InnoDB;

-- =====================================================================
-- 2. Data Population
-- =====================================================================

START TRANSACTION;

-- ---------------------------------------------------------------------
-- 2.1 Seed Departments (7 rows)
-- Note: Departments 6 & 7 have NO employees (Relational Orphan Edge Cases)
-- ---------------------------------------------------------------------
INSERT INTO departments (dept_id, dept_name, location, budget, is_active) VALUES
(1, 'Engineering', 'San Francisco', 2500000.00, b'1'),
(2, 'Data Science', 'New York', 1800000.00, b'1'),
(3, 'Product Management', 'Seattle', 1200000.00, b'1'),
(4, 'Executive Leadership', 'San Francisco', 3000000.00, b'1'),
(5, 'Sales & Marketing', 'Austin', 1500000.00, b'1'),
(6, 'Research & Development', 'Boston', 950000.00, b'1'),     -- Empty Department (0 employees)
(7, 'Legal & Compliance', 'Washington DC', 600000.00, b'0');    -- Empty & Inactive Department

-- ---------------------------------------------------------------------
-- 2.2 Seed Employees (25 rows)
-- Edge Cases:
-- - 2 Executives with manager_id IS NULL (Anchors for Recursive CTEs: emp 1 & 2)
-- - 5-Tier Hierarchy: 1 -> 3 -> 4 -> 5 -> 6, 7
-- - 3 Unassigned employees with dept_id IS NULL (emp 23, 24, 25)
-- - Deliberate Salary Ties in Dept 1 (emp 5 & 8 at $130,000; emp 6 & 9 at $110,000)
-- - Variable Compensation: Only ~25% have non-null commission_pct (emp 17, 18, 19, 20)
-- - String Edge Cases: Leading/trailing spaces (emp 21), lowercase names (emp 22)
-- - Date Edge Cases: Leap year (emp 23: 2024-02-29), Month-end (emp 24: 2024-04-30)
-- ---------------------------------------------------------------------
INSERT INTO employees (
    emp_id, first_name, last_name, email, hire_date, job_title, salary, 
    commission_pct, dept_id, manager_id, skills
) VALUES
-- Level 1: CEO & Board Chair (Roots, manager_id IS NULL)
(1, 'Arthur', 'Pendelton', 'arthur.p@company.com', '2019-01-15', 'Chief Executive Officer', 290000.00, NULL, 4, NULL, 'SQL,Linux,AWS'),
(2, 'Beatrice', 'Vance', 'beatrice.v@company.com', '2019-03-01', 'Chief Operating Officer', 260000.00, NULL, 4, NULL, 'SQL,Python'),

-- Level 2: VPs (reporting to CEO, emp 1)
(3, 'Charles', 'Montgomery', 'charles.m@company.com', '2019-06-15', 'VP of Engineering', 210000.00, NULL, 1, 1, 'SQL,Python,Docker,Linux,AWS'),
(10, 'Diana', 'Prince', 'diana.p@company.com', '2020-01-10', 'VP of Data Science', 205000.00, NULL, 2, 1, 'SQL,Python,Machine Learning,AWS'),
(14, 'Fiona', 'Gallagher', 'fiona.g@company.com', '2020-05-18', 'VP of Product', 195000.00, NULL, 3, 1, 'SQL'),
(17, 'Gordon', 'Gekko', 'gordon.g@company.com', '2020-08-01', 'VP of Global Sales', 185000.00, 0.25, 5, 1, 'SQL'),

-- Level 3: Directors (reporting to VPs)
(4, 'Danielle', 'Taylor', 'danielle.t@company.com', '2020-09-01', 'Director of Infrastructure', 170000.00, NULL, 1, 3, 'Linux,Docker,AWS'),
(11, 'Evan', 'Wright', 'evan.w@company.com', '2021-02-15', 'Director of AI Research', 165000.00, NULL, 2, 10, 'Python,Machine Learning,AWS'),

-- Level 4: Managers & Leads
(5, 'Edward', 'Norton', 'edward.n@company.com', '2021-04-20', 'Backend Engineering Manager', 130000.00, NULL, 1, 4, 'SQL,Python,Docker'),
(8, 'Ian', 'Curtis', 'ian.c@company.com', '2021-07-15', 'DevOps Engineering Manager', 130000.00, NULL, 1, 4, 'Docker,Linux,AWS'), -- Salary tie with emp 5 ($130k)
(12, 'Helen', 'Mirren', 'helen.m@company.com', '2021-08-01', 'Lead ML Engineer', 145000.00, NULL, 2, 11, 'Python,Machine Learning'),
(15, 'George', 'Clark', 'george.c@company.com', '2021-10-10', 'Principal Product Manager', 140000.00, NULL, 3, 14, 'SQL'),
(18, 'Harvey', 'Specter', 'harvey.s@company.com', '2022-01-10', 'Senior Enterprise Account Exec', 120000.00, 0.20, 5, 17, 'SQL'),

-- Level 5: Senior & Junior Engineers / Specialists (reporting to Managers)
(6, 'Fiona', 'Apple', 'fiona.a@company.com', '2022-03-01', 'Senior Backend Engineer', 110000.00, NULL, 1, 5, 'SQL,Python,Docker'),
(9, 'Hannah', 'Abbott', 'hannah.a@company.com', '2022-05-15', 'Senior Platform Engineer', 110000.00, NULL, 1, 8, 'Docker,Linux,AWS'), -- Salary tie with emp 6 ($110k)
(7, 'Gabriel', 'Byrne', 'gabriel.b@company.com', '2022-09-15', 'Junior Backend Engineer', 82000.00, NULL, 1, 5, 'Python,Linux'),      -- Bench employee
(13, 'Ian', 'Malcolm', 'ian.m@company.com', '2023-01-15', 'Data Scientist', 118000.00, NULL, 2, 12, 'Python,Machine Learning,SQL'),
(16, 'Jessica', 'Alba', 'jessica.a@company.com', '2023-04-01', 'Technical Product Manager', 105000.00, NULL, 3, 15, 'SQL'),
(19, 'Iris', 'West', 'iris.w@company.com', '2023-06-15', 'Account Executive', 85000.00, 0.15, 5, 18, 'SQL'),
(20, 'Jack', 'Reacher', 'jack.r@company.com', '2023-09-01', 'Inside Sales Representative', 65000.00, 0.10, 5, 18, 'SQL'),         -- Bench employee

-- Edge Case: Trailing/Leading whitespace in names (tests TRIM(), string normalization)
(21, '  Kevin  ', '  Bacon  ', 'kevin.b@company.com', '2023-11-15', 'Cloud Infrastructure Engineer', 112000.00, NULL, 1, 4, 'Linux,AWS,Docker'),

-- Edge Case: Lowercase name format (tests UPPER(), LOWER(), INITCAP emulation)
(22, 'quentin', 'tarantino', 'quentin.t@company.com', '2024-01-10', 'Multimedia & Creative Producer', 92000.00, NULL, 5, 17, 'Python'),

-- Edge Cases: Unassigned Employees (dept_id IS NULL) & Unique Calendar Dates
(23, 'Laura', 'Croft', 'laura.c@contractor.com', '2024-02-29', 'Independent Security Consultant', 150000.00, NULL, NULL, 3, 'Linux,Python,AWS'), -- Leap Year Hire & Unassigned Dept
(24, 'Miles', 'Davis', 'miles.d@contractor.com', '2024-04-30', 'Firmware Engineer', 125000.00, NULL, NULL, 3, 'Linux,Docker'),                     -- Month-End Hire & Unassigned Dept
(25, 'Nina', 'Simone', 'nina.s@advisor.com', '2024-05-15', 'Strategic Talent Advisor', 140000.00, NULL, NULL, 2, 'SQL');                             -- Unassigned Dept & Bench Employee

-- ---------------------------------------------------------------------
-- 2.3 Seed Projects (8 rows)
-- Edge Cases:
-- - Ongoing projects with end_date IS NULL (Projects 2, 4, 7)
-- - Unstaffed projects with 0 assignments (Projects 7 & 8)
-- - Keywords included for Full-Text Search: 'cloud', 'pipeline', 'migration', 'security', 'machine learning'
-- ---------------------------------------------------------------------
INSERT INTO projects (project_id, project_name, description, start_date, end_date, budget, status) VALUES
(1, 'NextGen Cloud Migration', 'Complete enterprise cloud infrastructure migration to AWS Kubernetes clusters with zero-downtime database replication.', '2023-01-15', '2023-12-31', 850000.00, 'Completed'),
(2, 'Customer Churn AI Pipeline', 'End-to-end machine learning analytics pipeline predicting user churn patterns using historical transaction telemetry.', '2023-06-01', NULL, 620000.00, 'Active'), -- Ongoing
(3, 'Global E-Commerce Mobile App', 'Cross-platform mobile application supporting multi-currency checkout, inventory synchronization, and localized pricing.', '2023-09-01', '2024-08-31', 750000.00, 'Completed'),
(4, 'Enterprise SSO & Security Audit', 'Zero-trust security audit and enterprise single sign-on (SSO) integration across corporate applications and API gateways.', '2024-01-10', NULL, 340000.00, 'Active'), -- Ongoing
(5, 'Automated Data Warehouse Pipeline', 'High-throughput ETL pipeline streaming transactional MySQL tables into analytical columnar data stores.', '2024-02-01', '2024-11-30', 490000.00, 'Active'),
(6, 'Brand Identity & Marketing Campaign', 'Global digital marketing relaunch across social channels targeting high-value enterprise accounts.', '2024-03-01', '2024-06-30', 180000.00, 'Completed'),
(7, 'Distributed Ledger Microservice', 'Autonomous distributed blockchain ledger service for verifiable supply chain provenance tracking.', '2024-05-01', NULL, 550000.00, 'Planning'),     -- Unstaffed & Ongoing
(8, 'Legacy Monolith Decomposition', 'Incremental refactoring of PHP monolith services into containerized Go and Python cloud microservices.', '2024-06-01', '2025-06-01', 920000.00, 'On Hold');   -- Unstaffed

-- ---------------------------------------------------------------------
-- 2.4 Seed Employee Projects (22 assignments)
-- Edge Cases:
-- - Cross-department assignments (e.g. Data Scientist working on Cloud Migration)
-- - Performance ratings 1 to 5, plus deliberate NULL ratings for ongoing work
-- - Bench employees (emp 7, 20, 25 have NO assignments here)
-- - Projects 7 & 8 have NO assignments here
-- ---------------------------------------------------------------------
INSERT INTO employee_projects (emp_id, project_id, role, hours_allocated, performance_rating, assigned_date) VALUES
-- Project 1 (Cloud Migration - Completed)
(3, 1, 'Executive Sponsor', 10, 5, '2023-01-15'),
(4, 1, 'Lead Cloud Architect', 40, 5, '2023-01-15'),
(5, 1, 'Backend Tech Lead', 35, 4, '2023-01-20'),
(6, 1, 'Senior Backend Engineer', 40, 4, '2023-02-01'),
(8, 1, 'DevOps Specialist', 35, 5, '2023-01-20'),
(9, 1, 'Platform Engineer', 40, 4, '2023-02-01'),

-- Project 2 (AI Pipeline - Active)
(10, 2, 'Executive Sponsor', 10, NULL, '2023-06-01'),
(11, 2, 'Lead AI Researcher', 35, 5, '2023-06-01'),
(12, 2, 'Machine Learning Engineer', 40, 4, '2023-06-15'),
(13, 2, 'Data Scientist', 40, NULL, '2023-07-01'),

-- Project 3 (E-Commerce App - Completed)
(14, 3, 'Executive Sponsor', 10, 4, '2023-09-01'),
(15, 3, 'Principal Product Manager', 30, 5, '2023-09-01'),
(16, 3, 'Product Owner', 35, 4, '2023-09-15'),
(6, 3, 'API Developer (Cross-Dept)', 20, 4, '2023-10-01'),
(18, 3, 'Commercial Strategy', 15, 4, '2023-09-15'),

-- Project 4 (Security Audit - Active)
(4, 4, 'Security Lead', 25, NULL, '2024-01-10'),
(8, 4, 'Infrastructure Hardening', 20, 5, '2024-01-15'),
(21, 4, 'Cloud Security Engineer', 35, NULL, '2024-01-20'),
(23, 4, 'External Penetration Tester', 40, 5, '2024-03-01'), -- Contractor assignment

-- Project 5 (Data Warehouse - Active)
(5, 5, 'Data Ingestion Tech Lead', 30, NULL, '2024-02-01'),
(13, 5, 'Pipeline Data Modeler', 25, NULL, '2024-02-15'),
(24, 5, 'Systems Consultant', 30, NULL, '2024-05-01'),        -- Contractor assignment

-- Project 6 (Marketing Campaign - Completed)
(17, 6, 'Executive Sponsor', 10, 4, '2024-03-01'),
(19, 6, 'Campaign Manager', 40, 5, '2024-03-01'),
(22, 6, 'Creative Designer', 35, 4, '2024-03-05');

-- ---------------------------------------------------------------------
-- 2.5 Seed Orders (25 rows)
-- Edge Cases:
-- - Consecutive dates & multi-day gaps (for Gap-and-Island analysis)
-- - Running totals & moving averages across 2024
-- - JSON variations: full objects, empty arrays `[]`, missing keys, and NULLs
-- ---------------------------------------------------------------------
INSERT INTO orders (order_id, customer_name, order_date, total_amount, status, order_details) VALUES
-- Island 1: Jan 5, 6, 7 (Consecutive 3-day island)
(101, 'Acme Corp', '2024-01-05', 12500.00, 'Completed', 
 '{"items": [{"sku": "SRV-01", "name": "Dedicated Cloud Server", "qty": 2, "price": 5000.00}, {"sku": "SUP-01", "name": "24/7 Platinum Support", "qty": 1, "price": 2500.00}], "payment": "wire_transfer", "discount_pct": 5}'),

(102, 'Globex Inc', '2024-01-06', 4200.00, 'Completed', 
 '{"items": [{"sku": "LIC-01", "name": "Enterprise Annual License", "qty": 2, "price": 2100.00}], "payment": "credit_card", "discount_pct": 0}'),

(103, 'Initech LLC', '2024-01-07', 3200.00, 'Completed', 
 '{"items": [{"sku": "CON-01", "name": "Architecture Consultation", "hours": 16, "rate": 200.00}], "payment": "invoice", "discount_pct": 0}'),

-- Gap of 5 days...
-- Island 2: Jan 12, 13 (Consecutive 2-day island)
(104, 'Soylent Corp', '2024-01-12', 19500.00, 'Completed', 
 '{"items": [{"sku": "SRV-02", "name": "GPU Cluster Instance", "qty": 3, "price": 6500.00}], "payment": "wire_transfer", "discount_pct": 10}'),

(105, 'Hooli', '2024-01-13', 4500.00, 'Completed', 
 '{"items": [{"sku": "LIC-02", "name": "Developer Seat Pack", "qty": 9, "price": 500.00}], "payment": "credit_card"}'),

-- Gap of 10 days...
-- Island 3: Jan 23, 24, 25 (Consecutive 3-day island)
(106, 'Massive Dynamic', '2024-01-23', 28000.00, 'Completed', 
 '{"items": [{"sku": "ENT-01", "name": "Full Platform Deployment", "qty": 1, "price": 28000.00}], "payment": "wire_transfer", "priority": "high"}'),

(107, 'Stark Industries', '2024-01-24', 15600.00, 'Completed', 
 '{"items": [{"sku": "IOT-01", "name": "Telemetry Gateway Hub", "qty": 12, "price": 1300.00}], "payment": "credit_card", "priority": "high"}'),

(108, 'Wayne Enterprises', '2024-01-25', 22400.00, 'Completed', 
 '{"items": [{"sku": "SEC-01", "name": "Security Hardening Suite", "qty": 4, "price": 5600.00}], "payment": "wire_transfer"}'),

-- February Transactions (with Leap Day)
(109, 'Cyberdyne Systems', '2024-02-02', 8800.00, 'Completed', 
 '{"items": [{"sku": "AI-01", "name": "Neural Inference Engine", "qty": 2, "price": 4400.00}], "payment": "wire_transfer"}'),

(110, 'Umbrella Corp', '2024-02-14', 14200.00, 'Completed', 
 '{"items": [{"sku": "BIO-01", "name": "Sequencing Pipeline License", "qty": 1, "price": 14200.00}], "payment": "invoice"}'),

(111, 'Oscorp Industries', '2024-02-28', 6700.00, 'Completed', 
 '{"items": [{"sku": "DEV-01", "name": "Standard Development Node", "qty": 2, "price": 3350.00}], "payment": "credit_card"}'),

-- Edge Case: Leap Day Order (2024-02-29)
(112, 'Tyrell Corp', '2024-02-29', 31500.00, 'Completed', 
 '{"items": [{"sku": "REP-01", "name": "Synthetic Intelligence Cluster", "qty": 3, "price": 10500.00}], "payment": "wire_transfer"}'),

-- March Transactions
(113, 'Aperture Science', '2024-03-05', 5200.00, 'Completed', 
 '{"items": [{"sku": "LAB-01", "name": "Quantum Calibration Device", "qty": 1, "price": 5200.00}], "payment": "credit_card"}'),

(114, 'Black Mesa', '2024-03-15', 11400.00, 'Completed', 
 '{"items": [{"sku": "RES-01", "name": "Research Compute Cluster", "qty": 2, "price": 5700.00}], "payment": "invoice"}'),

-- Edge Case: Order with EMPTY JSON ARRAY `[]`
(115, 'Gringotts Tech', '2024-03-25', 9800.00, 'Completed', 
 '[]'),

-- April Transactions (Consecutive days 10, 11, 12)
(116, 'Nakatomi Trading', '2024-04-10', 16500.00, 'Completed', 
 '{"items": [{"sku": "FIN-01", "name": "High-Frequency Trading Gateway", "qty": 1, "price": 16500.00}], "payment": "wire_transfer"}'),

(117, 'Sterling Cooper', '2024-04-11', 4100.00, 'Completed', 
 '{"items": [{"sku": "MKT-01", "name": "Ad Campaign Attribution Suite", "qty": 1, "price": 4100.00}], "payment": "credit_card"}'),

(118, 'Dunder Mifflin', '2024-04-12', 1200.00, 'Completed', 
 '{"items": [{"sku": "PAP-01", "name": "Supply Chain Portal License", "qty": 1, "price": 1200.00}], "payment": "credit_card"}'),

-- Edge Case: Order with MISSING "items" KEY (tests JSON path robustness)
(119, 'Wonka Industries', '2024-04-20', 7300.00, 'Processing', 
 '{"notes": "Priority express fulfillment", "payment": "invoice", "gift_wrap": true}'),

-- Edge Case: Month-End Order (2024-04-30)
(120, 'Pied Piper', '2024-04-30', 8900.00, 'Completed', 
 '{"items": [{"sku": "CMP-01", "name": "Universal Compression SDK", "qty": 1, "price": 8900.00}], "payment": "credit_card"}'),

-- May Transactions
(121, 'Bluth Company', '2024-05-08', 2100.00, 'Completed', 
 '{"items": [{"sku": "HOM-01", "name": "Real Estate Listing Portal", "qty": 1, "price": 2100.00}], "payment": "credit_card"}'),

(122, 'Prestige Worldwide', '2024-05-18', 6400.00, 'Pending', 
 '{"items": [{"sku": "ENT-02", "name": "Event Hosting Server", "qty": 2, "price": 3200.00}], "payment": "invoice"}'),

-- Edge Cases: DELIBERATE NULL JSON VALUES (tests IS NULL vs JSON_TYPE)
(123, 'Vandelay Industries', '2024-05-25', 13500.00, 'Cancelled', 
 NULL),

(124, 'Kramerica Enterprises', '2024-05-26', 1500.00, 'Refunded', 
 NULL),

(125, 'Monsters Inc', '2024-05-28', 17800.00, 'Completed', 
 '{"items": [{"sku": "PWR-01", "name": "Industrial Energy Monitoring Hub", "qty": 2, "price": 8900.00}], "payment": "wire_transfer"}');

COMMIT;

-- =====================================================================
-- 3. Verification & Diagnostic Sanity Checks
-- =====================================================================

-- 3.1 Table Row Counts
SELECT 'departments' AS table_name, COUNT(*) AS total_rows FROM departments
UNION ALL
SELECT 'employees', COUNT(*) FROM employees
UNION ALL
SELECT 'projects', COUNT(*) FROM projects
UNION ALL
SELECT 'employee_projects', COUNT(*) FROM employee_projects
UNION ALL
SELECT 'orders', COUNT(*) FROM orders;

-- 3.2 Verify Key Edge Cases
SELECT 
    (SELECT COUNT(*) FROM employees WHERE dept_id IS NULL) AS unassigned_employees,
    (SELECT COUNT(*) FROM employees WHERE manager_id IS NULL) AS executive_anchors,
    (SELECT COUNT(*) FROM employees WHERE commission_pct IS NOT NULL) AS employees_with_commission,
    (SELECT COUNT(*) FROM departments d LEFT JOIN employees e ON d.dept_id = e.dept_id WHERE e.emp_id IS NULL) AS empty_departments,
    (SELECT COUNT(*) FROM projects p LEFT JOIN employee_projects ep ON p.project_id = ep.project_id WHERE ep.emp_id IS NULL) AS unstaffed_projects,
    (SELECT COUNT(*) FROM orders WHERE order_details IS NULL) AS orders_with_null_json;
