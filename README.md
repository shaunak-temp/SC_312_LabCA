Secure Coding Laboratory Assessment Report
Secure Task Management API using FastAPI
________________________________________
1. Introduction
This project implements a Secure Task Management API using the FastAPI framework. The primary objective of the system is to demonstrate the application of secure coding principles, including authentication, authorization, input validation, and secure data handling.
The system allows users to register, log in, create tasks, view tasks, and perform administrative operations, while ensuring that all actions are governed by secure coding practices.
________________________________________
2. Modules Implemented
The application is divided into the following modules:
•	main.py – Defines API endpoints and request handling
•	auth.py – Handles user authentication, session management, and authorization
•	security.py – Implements password hashing, verification, and validation
•	database.py – Stores user and task data (in-memory)
•	tasks.py – Contains task-related operations (create, view, delete)
•	models.py – Defines input validation schemas using Pydantic
•	logger.py – Implements logging for security auditing
________________________________________
3. Secure Coding Features Implemented
________________________________________
3.1 Input Validation
Description:
Input validation ensures that only properly formatted and valid data is accepted by the system, preventing malformed or malicious input.
Implementation Location:
•	models.py → Pydantic models (UserRegister, UserLogin, Task)
•	security.py → validate_password()
Details:
•	Email and password fields are validated
•	Password must meet minimum strength requirements
•	Task input is validated before processing
________________________________________
3.2 Password Hashing
Description:
Passwords are never stored in plaintext. Instead, they are hashed using a secure cryptographic algorithm.
Implementation Location:
•	security.py → hash_password()
Details:
•	Uses bcrypt hashing algorithm
•	Salt is applied automatically
•	Protects against password leaks and database compromise
________________________________________
3.3 Secure Password Verification
Description:
User credentials are verified securely without exposing sensitive data.
Implementation Location:
•	security.py → verify_password()
•	auth.py → login_user()
Details:
•	Compares hashed password with user input
•	Prevents direct comparison of plaintext passwords
________________________________________
3.4 Authentication
Description:
Ensures that only valid users can access the system.
Implementation Location:
•	auth.py → login_user()
Details:
•	Validates user credentials
•	Generates a unique session token upon successful login
________________________________________
3.5 Session Management (Token-Based)
Description:
Maintains user sessions securely using tokens.
Implementation Location:
•	auth.py → login_user(), get_user_from_token()
Details:
•	Generates UUID-based session tokens
•	Tokens are required for accessing protected endpoints
•	Prevents unauthorized access
________________________________________
3.6 Authorization (Role-Based Access Control)
Description:
Restricts access to certain functionalities based on user roles.
Implementation Location:
•	tasks.py → delete_task()
•	auth.py → role checking
Details:
•	Only admin users can delete tasks
•	Normal users have restricted access
________________________________________
3.7 Exception Handling
Description:
Ensures safe execution by handling runtime errors gracefully.
Implementation Location:
•	auth.py, tasks.py, security.py
Details:
•	Uses HTTP exceptions for error responses
•	Prevents application crashes
•	Provides meaningful error messages
________________________________________
3.8 Logging (Security Auditing)
Description:
Tracks critical system events for auditing and monitoring.
Implementation Location:
•	logger.py → log_event()
•	Used in auth.py and tasks.py
Details:
•	Logs user registration, login attempts, and task actions
•	Helps detect suspicious activity
________________________________________
4. Security Testing Approach
Testing focused on validating:
•	Authentication mechanisms
•	Authorization restrictions
•	Input validation
•	Session handling
•	Error handling
________________________________________
5. Test Cases
________________________________________
5.1 Authentication Test Cases
Test Case	Input	Expected Output
Valid Login	Correct email & password	Login successful, token generated
Invalid Password	Correct email, wrong password	Error: Invalid credentials
Non-existent User	Unknown email	Error: User not found
________________________________________
5.2 Input Validation Test Cases
Test Case	Input	Expected Output
Invalid Email	"abc"	Validation error
Weak Password	"123"	Error: Weak password
Empty Fields	""	Validation error
________________________________________
5.3 Authorization Test Cases
Test Case	Input	Expected Output
User deletes tasks	User token	Access denied
Admin deletes tasks	Admin token	Tasks deleted successfully
________________________________________
5.4 Session Management Test Cases
Test Case	Input	Expected Output
Valid Token	Proper token	Access granted
Invalid Token	Random string	Error: Invalid session
Missing Token	No token provided	Access denied
________________________________________
5.5 Task Management Test Cases
Test Case	Input	Expected Output
Create Task	Valid token + task	Task added
View Tasks	Valid token	User-specific tasks displayed
Unauthorized Access	Invalid token	Access denied
________________________________________
5.6 Security/Attack Test Cases
Test Case	Input	Expected Output
Brute Force Login	Multiple wrong attempts	Logged in system logs
Injection Attempt	' OR 1=1 --	Input rejected
Long Input	1000+ characters	System handles safely
________________________________________

