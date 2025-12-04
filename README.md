# Authentication System (Python)

A simple **User Authentication and Authorization system** in Python that supports:  

- User registration and login  
- Password hashing using `SHA-256`  
- Account locking after multiple failed login attempts  
- Role-based permissions (Normal User vs Admin)  
- Command-line menu with actions based on permissions 

---

## Features

### Users
- Can register and log in  
- Can only access actions allowed by their permissions  
- Account locks automatically after 5 failed login attempts  

### Admins
- Can register as admin and have elevated permissions  
- Permissions include: `read`, `write`, `delete`, `view_logs`  

### Menu Options
- `Read file` – available to all users  
- `Write file` – admin only  
- `Delete file` – admin only  
- `View security logs` – admin only  

---

## How to Use

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/auth-system.git
2. Navigate to the project folder:
    ```bash
   cd auth-system
3. Run the main script:
    ```bash
   python main.py
4. Follow on screen prompts to register or login.
