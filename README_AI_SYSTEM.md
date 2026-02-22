# 🤖 AI-Powered Incident Response System

A comprehensive autonomous incident response system that uses AI to analyze system problems and automatically implement solutions.

## 🌟 Features

### 🧠 AI-Powered Analysis
- **Groq API Integration**: Uses advanced LLM for intelligent problem analysis
- **Real-time Anomaly Detection**: Detects memory leaks, crash loops, and database saturation
- **Root Cause Analysis**: AI provides detailed analysis of system issues
- **Automated Solutions**: AI-driven remediation actions

### 📊 Live Dashboard
- **Real-time Metrics**: CPU, Memory, GPU, Database connections monitoring
- **Interactive Chat**: Chat with AI DevOps agent for system insights
- **Incident Management**: Visual incident cards with detailed analysis
- **Solution Tracking**: Track applied solutions and their effectiveness

### 🔧 Automated Problem Solving
- **Memory Leak Resolution**: Automatic cache clearing, process termination, service restart
- **Crash Loop Handling**: System resource checks, temporary file cleanup, service resets
- **Database Saturation**: Connection pool optimization, idle connection termination

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- Groq API Key (provided)

### Installation & Launch

1. **Navigate to project directory:**
   ```bash
   cd d:\new_p\Hackthon-project
   ```

2. **Run the automated launcher:**
   ```bash
   python start_system.py
   ```

This script will:
- ✅ Check and install all requirements
- 🚀 Start the backend API server (port 5000)
- 🎨 Start the React dashboard (port 3000)
- 🌐 Open the dashboard in your browser

### Manual Setup (Alternative)

#### Backend Setup:
```bash
cd backend
pip install -r requirements.txt
python api_server.py
```

#### Frontend Setup:
```bash
cd dashboard/Codelite/react-app
npm install
npm start
```

## 🎯 Usage

### 1. Monitor System Health
- View real-time metrics in the dashboard
- System health indicator shows overall status
- Connection status shows backend connectivity

### 2. Trigger Test Incidents
Use the right sidebar buttons to test different scenarios:
- 🧠 **Trigger Memory Leak**: Simulates memory usage >80%
- 💥 **Trigger Crash Loop**: Simulates service restarts >5
- 🗄️ **Trigger DB Saturation**: Simulates database connections >95%

### 3. AI Analysis & Solutions
- When incidents are detected, click on incident cards to expand
- Click "🧠 Get AI Analysis" for detailed problem analysis
- Click "🔧 Auto-Solve Problem" to apply automated solutions
- View solution results and success rates

### 4. Chat with AI Agent
- Ask questions about system status in the chat panel
- Get real-time insights and recommendations
- Natural language interaction with your DevOps assistant

## 🔌 API Endpoints

### System Health
- `GET /api/health` - Health check
- `GET /api/metrics` - Get current metrics
- `POST /api/metrics` - Update metrics

### Incident Management
- `GET /api/incidents` - Get current incidents
- `POST /api/analyze` - Analyze problem with AI
- `POST /api/solve` - Apply automated solution
- `POST /api/trigger-incident` - Trigger test incident

### AI Interaction
- `POST /api/chat` - Chat with AI agent
- `GET /api/health-report` - Get comprehensive health report

### Logs
- `GET /api/logs` - Get system logs
- `POST /api/logs` - Add log entry

## 🧠 AI Capabilities

### Problem Analysis
The AI agent analyzes:
- System metrics and trends
- Error logs and patterns
- Historical incident data
- Performance indicators

### Solution Recommendations
For each problem type, AI provides:
- **Memory Leaks**: Cache clearing, service restart, process optimization
- **Crash Loops**: Resource allocation, configuration fixes, gradual restarts
- **DB Saturation**: Connection optimization, query tuning, pool adjustments

### Automated Actions
The system can automatically:
- Clear system caches and temporary files
- Terminate memory-intensive processes
- Restart critical services safely
- Optimize database connection pools
- Generate comprehensive reports

## 📁 Project Structure

```
Hackthon-project/
├── backend/                    # Python backend services
│   ├── ai_agent.py            # Groq AI integration
│   ├── problem_solver.py      # Automated problem solving
│   ├── api_server.py          # Flask API server
│   └── requirements.txt      # Python dependencies
├── dashboard/Codelite/        # React frontend
│   └── react-app/
│       ├── src/
│       │   ├── components/    # React components
│       │   ├── services/      # API services
│       │   └── App.jsx        # Main application
│       └── package.json       # Node dependencies
├── start_system.py           # Automated launcher
└── README_AI_SYSTEM.md       # This file
```

## 🔧 Configuration

### Groq API Key
The system uses the provided Groq API key: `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`

To change the API key:
1. Edit `backend/ai_agent.py`
2. Modify the `api_key` parameter in the `__init__` method

### Detection Thresholds
Adjust detection thresholds in `dashboard/Codelite/anomaly_detection/detectors/`:
- **Memory Leak**: Default 80% threshold
- **Crash Loop**: Default 5 restarts threshold  
- **DB Saturation**: Default 95% connections threshold

## 🧪 Testing

### Test Scenarios
1. **Memory Leak Test**
   - Click "🧠 Trigger Memory Leak"
   - Watch AI analyze and suggest solutions
   - Apply automated solutions

2. **Crash Loop Test**
   - Click "💥 Trigger Crash Loop"
   - Monitor AI detection and analysis
   - Verify automated remediation

3. **Database Saturation Test**
   - Click "🗄️ Trigger DB Saturation"
   - Observe AI problem identification
   - Track solution effectiveness

### Performance Monitoring
- Monitor response times in browser dev tools
- Check backend logs for AI processing times
- Verify real-time updates every 3 seconds

## 🚨 Troubleshooting

### Backend Issues
- **Port 5000 in use**: Change port in `api_server.py`
- **Missing dependencies**: Run `pip install -r backend/requirements.txt`
- **API key errors**: Verify Groq API key is valid

### Frontend Issues
- **Port 3000 in use**: React will automatically try next available port
- **Missing node_modules**: Run `npm install` in react-app directory
- **CORS errors**: Ensure backend is running before frontend

### AI Integration Issues
- **API timeouts**: Check internet connection and Groq service status
- **Invalid responses**: Verify API key and model availability
- **Rate limiting**: Groq has rate limits, wait between requests

## 📈 Monitoring & Analytics

### System Metrics
- CPU usage percentage
- Memory usage percentage  
- GPU usage percentage
- Database connection usage
- Service restart count
- Idle connection count

### AI Analytics
- Analysis accuracy tracking
- Solution success rates
- Response time monitoring
- Incident resolution time

### Dashboard Features
- Real-time metric updates (3-second intervals)
- Interactive incident cards
- Expandable AI analysis panels
- Solution execution tracking
- Chat interface with AI agent

## 🔮 Future Enhancements

- [ ] Multi-cloud provider support
- [ ] Advanced anomaly detection algorithms
- [ ] Integration with monitoring tools (Prometheus, Grafana)
- [ ] Mobile application
- [ ] Alert notifications (Email, Slack, SMS)
- [ ] Historical trend analysis
- [ ] Predictive maintenance
- [ ] Custom AI model training

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review backend logs for error messages
3. Verify all prerequisites are installed
4. Check network connectivity for AI API calls

---

**🚀 Your AI-Powered Incident Response System is ready!**
