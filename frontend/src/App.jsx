import React, { useState, useEffect } from 'react';
import {
  ThemeProvider,
  createTheme,
  CssBaseline,
  Container,
  Grid,
  Paper,
  Typography,
  Box,
  Fab,
  Badge,
  IconButton,
  Drawer,
  useTheme,
  useMediaQuery
} from '@mui/material';
import {
  Chat as ChatIcon,
  SmartToy as AIIcon,
  Refresh as RefreshIcon,
  Assessment as DashboardIcon
} from '@mui/icons-material';
import axios from 'axios';

import Dashboard from './components/Dashboard.js';
import ChatBot from './components/ChatBot.js';
import SystemMetrics from './components/SystemMetrics.js';

// Create dark theme
const darkTheme = createTheme({
  palette: {
    mode: 'dark',
    background: {
      default: '#0a0e27',
      paper: '#151932',
    },
    primary: {
      main: '#00acc1',
      light: '#00e676',
      dark: '#0097a7',
    },
    secondary: {
      main: '#7c4dff',
    },
    success: {
      main: '#00e676',
    },
    warning: {
      main: '#ff9800',
    },
    error: {
      main: '#f44336',
    },
    info: {
      main: '#2196f3',
    },
    text: {
      primary: '#ffffff',
      secondary: '#b0bec5',
    },
  },
  typography: {
    fontFamily: '"Inter", "Roboto", "Helvetica", "Arial", sans-serif',
    h4: {
      fontWeight: 700,
    },
    h6: {
      fontWeight: 600,
    },
  },
  components: {
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 12,
          background: 'linear-gradient(145deg, #151932 0%, #1a1f3a 100%)',
          border: '1px solid rgba(42, 63, 95, 0.5)',
          boxShadow: '0 8px 32px rgba(0, 0, 0, 0.3)',
        },
      },
    },
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          textTransform: 'none',
          fontWeight: 600,
        },
      },
    },
    MuiChip: {
      styleOverrides: {
        root: {
          borderRadius: 6,
          fontWeight: 600,
        },
      },
    },
  },
});

const API_BASE_URL = 'http://localhost:5001';

function App() {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const [systemStatus, setSystemStatus] = useState(null);
  const [latestAnalysis, setLatestAnalysis] = useState(null);
  const [chatOpen, setChatOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [notification, setNotification] = useState({ open: false, message: '', severity: 'info' });

  useEffect(() => {
    fetchSystemStatus();
    fetchLatestAnalysis();
    
    // Set up periodic updates
    const interval = setInterval(() => {
      fetchSystemStatus();
    }, 30000); // Update every 30 seconds

    return () => clearInterval(interval);
  }, []);

  const fetchSystemStatus = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/system-status`);
      setSystemStatus(response.data);
    } catch (error) {
      console.error('Failed to fetch system status:', error);
    }
  };

  const fetchLatestAnalysis = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/api/latest-analysis`);
      setLatestAnalysis(response.data);
    } catch (error) {
      console.error('Failed to fetch latest analysis:', error);
    }
  };

  const runLogAnalysis = async () => {
    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE_URL}/api/run-log-analysis`);
      if (response.data.success) {
        setLatestAnalysis(response.data.results);
        showNotification('Log analysis completed successfully', 'success');
      } else {
        showNotification('Failed to run log analysis', 'error');
      }
    } catch (error) {
      console.error('Failed to run log analysis:', error);
      showNotification('Failed to run log analysis', 'error');
    } finally {
      setLoading(false);
    }
  };

  const showNotification = (message, severity = 'info') => {
    setNotification({ open: true, message, severity });
    setTimeout(() => {
      setNotification(prev => ({ ...prev, open: false }));
    }, 6000);
  };

  return (
    <ThemeProvider theme={darkTheme}>
      <CssBaseline />
      <Box sx={{ 
        minHeight: '100vh', 
        bgcolor: 'background.default',
        display: 'flex',
        flexDirection: 'column'
      }}>
        
        {/* Header */}
        <Box sx={{
          background: 'linear-gradient(90deg, rgba(10, 14, 39, 0.9) 0%, rgba(21, 25, 50, 0.9) 100%)',
          backdropFilter: 'blur(20px)',
          borderBottom: '1px solid rgba(42, 63, 95, 0.5)',
          p: 2,
          mb: 3
        }}>
          <Container maxWidth="xl">
            <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
              <Box sx={{ display: 'flex', alignItems: 'center' }}>
                <DashboardIcon sx={{ mr: 2, color: 'primary.main', fontSize: 32 }} />
                <Typography variant="h4" sx={{ fontWeight: 700, color: 'primary.main' }}>
                  Agentic AI Dashboard
                </Typography>
              </Box>
              
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                <IconButton 
                  color="inherit" 
                  onClick={runLogAnalysis}
                  disabled={loading}
                  sx={{ '&:hover': { color: 'primary.main' } }}
                >
                  <RefreshIcon />
                </IconButton>
                
                <Fab
                  color="primary"
                  aria-label="chat"
                  sx={{ 
                    width: 48,
                    height: 48,
                    background: 'linear-gradient(45deg, #00acc1 0%, #00e676 100%)',
                    '&:hover': {
                      transform: 'scale(1.1)',
                      boxShadow: '0 8px 30px rgba(0, 172, 193, 0.6)',
                    }
                  }}
                  onClick={() => setChatOpen(true)}
                >
                  <Badge badgeContent={0} color="error">
                    <ChatIcon sx={{ fontSize: 24 }} />
                  </Badge>
                </Fab>
              </Box>
            </Box>
          </Container>
        </Box>

        {/* Main Content */}
        <Container maxWidth="xl" sx={{ flex: 1, mb: 3 }}>
          <Grid container spacing={3}>
            <Grid item xs={12} lg={8}>
              <Dashboard 
                systemStatus={systemStatus}
                latestAnalysis={latestAnalysis}
                onRunAnalysis={runLogAnalysis}
                loading={loading}
              />
            </Grid>
            <Grid item xs={12} lg={4}>
              <SystemMetrics systemStatus={systemStatus} />
            </Grid>
          </Grid>
        </Container>

        {/* ChatBot Drawer */}
        <Drawer
          anchor="right"
          open={chatOpen}
          onClose={() => setChatOpen(false)}
          sx={{
            '& .MuiDrawer-paper': {
              width: isMobile ? '100%' : 400,
              background: 'linear-gradient(180deg, #0a0e27 0%, #151932 100%)',
            },
          }}
        >
          <ChatBot onClose={() => setChatOpen(false)} />
        </Drawer>

        {/* Notification */}
        {notification.open && (
          <Box sx={{
            position: 'fixed',
            top: 20,
            right: 20,
            zIndex: 9999,
            p: 2,
            background: 'linear-gradient(45deg, rgba(21, 25, 50, 0.9) 0%, rgba(26, 31, 58, 0.9) 100%)',
            backdropFilter: 'blur(20px)',
            border: '1px solid rgba(42, 63, 95, 0.5)',
            borderRadius: 2,
            boxShadow: '0 8px 32px rgba(0, 0, 0, 0.3)',
            maxWidth: 300
          }}>
            <Typography variant="body2" color="text.primary">
              {notification.message}
            </Typography>
          </Box>
        )}
      </Box>
    </ThemeProvider>
  );
}

export default App;
