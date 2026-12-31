# TESTING REPORT
## Project: Cybersecurity Log Analyzer

### 1. Introduction
The project was tested to verify whether it correctly identifies failed login attempts and classifies security risks.

### 2. Testing Environment
- Operating System: Windows
- Programming Language: Python
- Editor: Visual Studio Code

### 3. Test Cases

| Test Case | Expected Result | Status |
|---|---|---|
| Detect failed login attempts | Failed attempts identified | PASS |
| Identify IP addresses | IP addresses extracted | PASS |
| Count failed attempts | Correct count displayed | PASS |
| Identify high-risk IP | HIGH risk displayed for 3 or more attempts | PASS |
| Identify low-risk IP | LOW risk displayed for fewer than 3 attempts | PASS |
| Generate CSV report | CSV report created successfully | PASS |

### 4. Test Results
The program successfully analyzed the sample authentication logs.

- 192.168.1.25: 3 failed attempts – HIGH risk.
- 10.0.0.8: 2 failed attempts – LOW risk.

### 5. Conclusion
Testing confirmed that the Cybersecurity Log Analyzer successfully detects failed login attempts, identifies IP addresses, classifies risk levels and generates a CSV security report.