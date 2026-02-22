# Full Stack Login Authentication System

A complete full-stack authentication system built with React (Vite) frontend and Flask backend with PostgreSQL database.

## 🚀 Tech Stack

### Frontend
- **React 18** with Vite
- **Axios** for HTTP requests
- **TailwindCSS** for modern UI styling
- **Functional Components** with Hooks

### Backend
- **Python Flask** web framework
- **Flask SQLAlchemy** for ORM
- **Flask CORS** for cross-origin requests
- **MySQL** database
- **Werkzeug** for password hashing

### Database Schema
```sql
users table:
- id (Primary Key, Integer, AUTO_INCREMENT)
- email (Unique, Not Null, VARCHAR(120))
- password_hash (Not Null, VARCHAR(255))
- created_at (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP)
```

## 📁 Project Structure

```
/project-root
├── README.md
├── frontend/
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── index.html
│   └── src/
│       ├── main.jsx
│       ├── App.jsx
│       ├── Login.jsx
│       ├── api.js
│       └── index.css
└── backend/
    ├── app.py
    ├── models.py
    ├── logger_config.py
    └── requirements.txt
```

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- Git

### 1. Database Setup (MySQL)

#### Install MySQL

**Windows:**
```bash
# Download and install from https://dev.mysql.com/downloads/mysql/
# Or use Chocolatey:
choco install mysql
```

**macOS:**
```bash
# Using Homebrew:
brew install mysql
brew services start mysql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install mysql-server mysql-client
sudo systemctl start mysql
sudo systemctl enable mysql
```

#### Create Database
```bash
# Connect to MySQL
mysql -u root -p

# Create database
CREATE DATABASE login_db;

# Create user (optional, recommended for production)
CREATE USER 'login_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON login_db.* TO 'login_user'@'localhost';
FLUSH PRIVILEGES;

# Exit MySQL
EXIT;
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set environment variable
# Windows:
set DATABASE_URL=mysql://username:password@localhost:3306/login_db
# macOS/Linux:
export DATABASE_URL=mysql://username:password@localhost:3306/login_db

# Run the Flask application
python app.py
```

The backend will start on `http://192.168.1.121:5000`

### 3. Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will start on `http://192.168.1.121:3000`

## 📋 Available API Endpoints

### Authentication Endpoints

#### Register User
```http
POST /register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "created_at": "2024-01-01T12:00:00"
  }
}
```

#### Login User
```http
POST /login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "created_at": "2024-01-01T12:00:00"
  }
}
```

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "running"
}
```

### System Monitoring Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "running"
}
```

#### System Information
```http
GET /system/info
```

Get detailed system information (CPU, RAM, Disk, Network, Process info).

#### System Summary
```http
GET /system/summary
```

Get system resource summary (CPU %, RAM %, Disk %).

#### Memory Status
```http
GET /memory-status
```

**Response:**
```json
{
  "process_memory": {
    "usage_mb": 150.25,
    "usage_percent": 2.1,
    "vms_mb": 180.50
  },
  "system_memory": {
    "total_gb": 16.0,
    "available_gb": 8.5,
    "used_gb": 7.5,
    "percent": 46.9
  },
  "timestamp": "2024-01-01T12:00:00"
}
```

### Simulation Endpoints

#### Memory Leak Simulation
```http
POST /memory-leak
Content-Type: application/json

{
  "duration": 2,
  "threshold": 200,
  "increment": 8
}
```

Triggers memory leak simulation for testing monitoring systems.

#### Production Crash Simulation
```http
POST /production-crash
Content-Type: application/json

{
  "cycles": 5
}
```

Simulates production service crash with detailed error logging.

### Security Endpoints

#### Security Status
```http
GET /security/status
```

Get ML security system status and blocked IPs.

#### Unblock IP
```http
POST /security/unblock
Content-Type: application/json

{
  "ip_address": "192.168.1.100"
}
```

Manually unblock an IP address.

### Environment Variables

Create a `.env` file in the backend directory:

```env
DATABASE_URL=mysql://username:password@localhost:3306/login_db
```

### Database URL Format
```
mysql://[username]:[password]@[host]:[port]/[database_name]
```

Examples:
- `mysql://root:password@localhost:3306/login_db`
- `mysql://login_user:secure_password@localhost:3306/login_db`

## 📝 Logging

The application includes comprehensive logging that tracks:
- Server startup
- Registration attempts
- Login attempts (success/failure)
- Errors

Logs are stored in `backend/logs.txt` with the format:
```
2024-01-01 12:00:00 - INFO - Flask server starting on port 5000
2024-01-01 12:00:05 - INFO - Login attempt for email: user@example.com
2024-01-01 12:00:06 - INFO - Login successful for: user@example.com
```

## 🔒 Security Features

- **Password Hashing**: Uses Werkzeug's `generate_password_hash()` and `check_password_hash()`
- **Input Validation**: Validates empty fields and email format
- **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection
- **CORS Configuration**: Properly configured for frontend-backend communication
- **Error Handling**: Comprehensive error handling without exposing sensitive information

## 🤖 AI Agent Dashboard

### Overview
Intelligent monitoring dashboard that uses AI to analyze system logs and automatically solve problems.

### Quick Start
```bash
# Terminal 1: Start Dashboard Backend
cd dashboard/backend
pip install -r requirements.txt
set GROQ_API_KEY=your_groq_api_key
python app.py

# Terminal 2: Start Dashboard Frontend  
cd dashboard/frontend
npm install
npm start

# Access Dashboard
http://192.168.1.121:3001
```

### Features
- **🧠 AI-Powered Analysis**: Uses Groq API to analyze system logs
- **🔍 Problem Detection**: Automatically identifies errors, warnings, and performance issues  
- **⚡ Automated Solutions**: Executes fixes directly from dashboard
- **📊 Real-time Monitoring**: Live log streaming and system status
- **🎨 Dark Theme**: Modern, easy-on-the-eyes dark UI

### Documentation
See `dashboard/README.md` for detailed setup and usage instructions.

## 🎯 Features

### Frontend Features
- ✅ Modern, responsive UI with TailwindCSS
- ✅ Real-time form validation
- ✅ Loading states during API calls
- ✅ Success and error message display
- ✅ User session management with localStorage
- ✅ Server status indicator
- ✅ Debug console logs
- ✅ Professional centered card design

### Backend Features
- ✅ RESTful API design
- ✅ Password hashing and verification
- ✅ Email uniqueness validation
- ✅ Comprehensive logging system
- ✅ Health check endpoint
- ✅ CORS support
- ✅ Error handling and validation
- ✅ Database migrations with SQLAlchemy

## 🚀 Running the Application

### Quick Start

1. **Start MySQL** and create the database
2. **Start Backend**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   set DATABASE_URL=mysql://root:password@localhost:3306/login_db
   python app.py
   ```
3. **Start Frontend**:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
4. **Access Application**:
   - Frontend: http://192.168.1.121:3000
   - Backend API: http://192.168.1.121:5000
   - Health Check: http://192.168.1.121:5000/health

## 🧪 Testing the Application

### Test Registration
1. Open http://192.168.1.121:3000
2. Use a tool like Postman or curl to test registration:
   ```bash
   curl -X POST http://192.168.1.121:5000/register \
   -H "Content-Type: application/json" \
   -d '{"email": "test@example.com", "password": "password123"}'
   ```

### Test Login
1. Use the frontend login form
2. Or test with curl:
   ```bash
   curl -X POST http://192.168.1.121:5000/login \
   -H "Content-Type: application/json" \
   -d '{"email": "test@example.com", "password": "password123"}'
   ```

## 🐛 Troubleshooting

### Common Issues

#### Database Connection Error
```
Error: could not connect to server
```
**Solution:**
- Ensure MySQL is running
- Check database name, username, and password
- Verify DATABASE_URL environment variable

#### CORS Error
```
Access to fetch at 'http://192.168.1.121:5000/login' from origin 'http://192.168.1.121:3000' has been blocked by CORS policy
```
**Solution:**
- Ensure backend is running on port 5000
- Check Flask-CORS configuration in app.py

#### Frontend Build Issues
```
Unknown at rule @tailwind
```
**Solution:**
- Run `npm install` to install TailwindCSS dependencies
- Ensure PostCSS configuration is correct

#### Port Already in Use
```
Address already in use
```
**Solution:**
- Kill the process using the port:
  ```bash
  # Windows
  netstat -ano | findstr :5000
  taskkill /PID <PID> /F
  
  # macOS/Linux
  lsof -ti:5000 | xargs kill -9
  ```

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [TailwindCSS Documentation](https://tailwindcss.com/docs)
- [MySQL Documentation](https://dev.mysql.com/doc/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

**Happy Coding! 🎉**
