# Security Architecture
## Project: Cybersecurity Log Analyzer

### 1. Project Objective
The objective is to develop a cybersecurity tool that analyzes login logs and identifies suspicious login activities.

### 2. Technologies Used
- Python
- Visual Studio Code
- Regular Expressions
- CSV Module

### 3. System Architecture
The system follows these steps:

1. Read the authentication log file.
2. Identify failed login attempts.
3. Extract IP addresses.
4. Count failed attempts for each IP address.
5. Classify risk levels.
6. Generate a security report in CSV format.

### 4. Risk Classification
- HIGH: Three or more failed login attempts.
- LOW: Fewer than three failed login attempts.

### 5. Security Features
- Detects repeated failed login attempts.
- Identifies suspicious IP addresses.
- Generates automated security reports.
- Helps administrators monitor login activities.

### 6. Conclusion
The Cybersecurity Log Analyzer provides a simple defensive security solution for identifying repeated login failures and monitoring potential security threats.