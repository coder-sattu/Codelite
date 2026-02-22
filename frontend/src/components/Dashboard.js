import React, { useState } from 'react';
import {
  Card,
  CardContent,
  Typography,
  Box,
  Grid,
  Button,
  Chip,
  LinearProgress,
  Avatar,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Alert,
  Fade
} from '@mui/material';
import {
  Warning as WarningIcon,
  Error as ErrorIcon,
  CheckCircle as CheckIcon,
  BugReport as BugIcon,
  Timeline as TimelineIcon,
  Assessment as AssessmentIcon
} from '@mui/icons-material';

const Dashboard = ({ systemStatus, latestAnalysis, onRunAnalysis, loading }) => {
  const getIssueIcon = (type) => {
    switch (type) {
      case 'memory_leak': return WarningIcon;
      case 'database_saturation': return ErrorIcon;
      case 'crash_loop': return BugIcon;
      case 'network_timeout': return WarningIcon;
      case 'disk_full': return ErrorIcon;
      default: return BugIcon;
    }
  };

  const getIssueColor = (severity) => {
    switch (severity) {
      case 'critical': return 'error';
      case 'high': return 'warning';
      case 'medium': return 'info';
      case 'low': return 'success';
      default: return 'default';
    }
  };

  const getSystemHealthColor = (status) => {
    if (!status) return 'default';
    const issues = ['cpu', 'memory', 'disk'].filter(key => 
      status[key] && status[key].status === 'warning'
    );
    if (issues.length === 0) return 'success';
    if (issues.length === 1) return 'warning';
    return 'error';
  };

  return (
    <Fade in={true} timeout={600}>
      <Box>
        {/* System Status Overview */}
        <Card sx={{ mb: 3 }}>
          <CardContent>
            <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
              <AssessmentIcon sx={{ mr: 2, color: 'primary.main' }} />
              System Overview
            </Typography>
            
            <Grid container spacing={3}>
              <Grid item xs={12} md={4}>
                <Box textAlign="center">
                  <Avatar sx={{ 
                    bgcolor: getSystemHealthColor(systemStatus) + '.main', 
                    width: 64, 
                    height: 64, 
                    mx: 'auto', 
                    mb: 2 
                  }}>
                    <TimelineIcon sx={{ fontSize: 32 }} />
                  </Avatar>
                  <Typography variant="h4" color={getSystemHealthColor(systemStatus) + '.main'} fontWeight={700}>
                    {systemStatus ? 'Healthy' : 'Checking...'}
                  </Typography>
                  <Typography variant="body2" color="text.secondary">
                    Overall System Status
                  </Typography>
                </Box>
              </Grid>

              {systemStatus && (
                <>
                  <Grid item xs={6} md={4}>
                    <Box textAlign="center">
                      <Typography variant="h6" color="primary.main" fontWeight={600}>
                        {systemStatus.cpu.usage_percent.toFixed(1)}%
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        CPU Usage
                      </Typography>
                      <LinearProgress
                        variant="determinate"
                        value={systemStatus.cpu.usage_percent}
                        sx={{ mt: 1, height: 8, borderRadius: 4 }}
                        color={systemStatus.cpu.status === 'healthy' ? 'success' : 'warning'}
                      />
                    </Box>
                  </Grid>

                  <Grid item xs={6} md={4}>
                    <Box textAlign="center">
                      <Typography variant="h6" color="primary.main" fontWeight={600}>
                        {systemStatus.memory.usage_percent.toFixed(1)}%
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        Memory Usage
                      </Typography>
                      <LinearProgress
                        variant="determinate"
                        value={systemStatus.memory.usage_percent}
                        sx={{ mt: 1, height: 8, borderRadius: 4 }}
                        color={systemStatus.memory.status === 'healthy' ? 'success' : 'warning'}
                      />
                    </Box>
                  </Grid>
                </>
              )}
            </Grid>
          </CardContent>
        </Card>

        {/* Analysis Controls */}
        <Card sx={{ mb: 3 }}>
          <CardContent>
            <Typography variant="h6" gutterBottom>
              Log Analysis
            </Typography>
            
            <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', mb: 2 }}>
              <Typography variant="body2" color="text.secondary">
                {latestAnalysis && latestAnalysis.timestamp 
                  ? `Last analysis: ${new Date(latestAnalysis.timestamp).toLocaleString()}`
                  : 'No analysis run yet'
                }
              </Typography>
              
              <Button
                variant="contained"
                onClick={onRunAnalysis}
                disabled={loading}
                sx={{
                  background: 'linear-gradient(45deg, #00acc1 0%, #00e676 100%)',
                  '&:hover': {
                    background: 'linear-gradient(45deg, #0097a7 0%, #00c853 100%)',
                  }
                }}
              >
                {loading ? 'Running Analysis...' : 'Run Analysis'}
              </Button>
            </Box>

            {loading && (
              <Alert severity="info" sx={{ mb: 2 }}>
                Running comprehensive log analysis... This may take a few moments.
              </Alert>
            )}
          </CardContent>
        </Card>

        {/* Detected Issues */}
        {latestAnalysis && latestAnalysis.issues && latestAnalysis.issues.length > 0 && (
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Detected Issues ({latestAnalysis.issues.length})
              </Typography>
              
              <List>
                {latestAnalysis.issues.map((issue, index) => {
                  const Icon = getIssueIcon(issue.type);
                  return (
                    <ListItem key={index} sx={{ 
                      border: '1px solid rgba(42, 63, 95, 0.3)',
                      borderRadius: 2,
                      mb: 1,
                      background: 'rgba(255, 255, 255, 0.02)'
                    }}>
                      <ListItemIcon>
                        <Avatar sx={{ bgcolor: getIssueColor(issue.severity) + '.main', width: 40, height: 40 }}>
                          <Icon />
                        </Avatar>
                      </ListItemIcon>
                      <ListItemText
                        primary={
                          <Box>
                            <Typography variant="subtitle2" color="text.primary">
                              {issue.title}
                            </Typography>
                            <Typography variant="body2" color="text.secondary">
                              {issue.description}
                            </Typography>
                          </Box>
                        }
                        secondary={
                          <Chip
                            label={issue.severity}
                            size="small"
                            color={getIssueColor(issue.severity)}
                            sx={{ mt: 1 }}
                          />
                        }
                      />
                    </ListItem>
                  );
                })}
              </List>
            </CardContent>
          </Card>
        )}

        {/* No Issues */}
        {latestAnalysis && latestAnalysis.issues && latestAnalysis.issues.length === 0 && (
          <Card>
            <CardContent sx={{ textAlign: 'center', py: 4 }}>
              <CheckIcon sx={{ fontSize: 64, color: 'success.main', mb: 2 }} />
              <Typography variant="h6" color="success.main" gutterBottom>
                No Issues Detected
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Your system is running smoothly with no detected problems.
              </Typography>
            </CardContent>
          </Card>
        )}
      </Box>
    </Fade>
  );
};

export default Dashboard;
