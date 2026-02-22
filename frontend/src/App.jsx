import React, { useState, useEffect } from 'react';
import Login from './Login';
import { authAPI } from './api';

function App() {
  const [user, setUser] = useState(null);
  const [serverStatus, setServerStatus] = useState('checking');

  useEffect(() => {
    // Check if user is logged in from localStorage
    const storedEmail = localStorage.getItem('userEmail');
    if (storedEmail) {
      setUser({ email: storedEmail });
    }

    // Check server health
    checkServerHealth();
  }, []);

  const checkServerHealth = async () => {
    try {
      const response = await authAPI.health();
      if (response.data.status === 'running') {
        setServerStatus('online');
        console.log('Server is running');
      }
    } catch (error) {
      setServerStatus('offline');
      console.error('Server is not accessible:', error);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('userEmail');
    setUser(null);
    console.log('User logged out');
  };

  const handleLoginSuccess = (userData) => {
    setUser(userData);
    console.log('User logged in:', userData);
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Server Status Indicator */}
      <div className="fixed top-4 right-4 z-50">
        <div className={`px-3 py-1 rounded-full text-xs font-medium ${
          serverStatus === 'online' 
            ? 'bg-green-100 text-green-800' 
            : serverStatus === 'offline'
            ? 'bg-red-100 text-red-800'
            : 'bg-yellow-100 text-yellow-800'
        }`}>
          {serverStatus === 'online' ? '🟢 Server Online' : 
           serverStatus === 'offline' ? '🔴 Server Offline' : 
           '🟡 Checking Server...'}
        </div>
      </div>

      {user ? (
        <div className="min-h-screen flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
          <div className="max-w-md w-full">
            <div className="rounded-xl shadow-lg bg-white p-8 text-center">
              <div className="mb-6">
                <div className="mx-auto h-16 w-16 rounded-full bg-green-100 flex items-center justify-center">
                  <svg className="h-8 w-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7"></path>
                  </svg>
                </div>
              </div>
              
              <h2 className="text-2xl font-bold text-gray-900 mb-2">
                Welcome Back!
              </h2>
              
              <p className="text-gray-600 mb-6">
                You are logged in as <span className="font-medium text-indigo-600">{user.email}</span>
              </p>
              
              <div className="space-y-3">
                <div className="bg-gray-50 rounded-lg p-4">
                  <p className="text-sm text-gray-600 mb-1">Logged in user email:</p>
                  <p className="text-sm font-mono text-gray-900">{user.email}</p>
                </div>
                
                <button
                  onClick={handleLogout}
                  className="w-full bg-red-600 hover:bg-red-700 text-white font-medium py-2 px-4 rounded-md transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
                >
                  Logout
                </button>
                
                <button
                  onClick={() => window.location.reload()}
                  className="w-full bg-gray-200 hover:bg-gray-300 text-gray-800 font-medium py-2 px-4 rounded-md transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500"
                >
                  Back to Login
                </button>
              </div>
            </div>
          </div>
        </div>
      ) : (
        <Login onLoginSuccess={handleLoginSuccess} />
      )}
    </div>
  );
}

export default App;
