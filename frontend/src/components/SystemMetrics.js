import React from 'react';
import {
  Card,
  CardContent,
  Typography,
  Box,
  Grid,
  LinearProgress,
  Avatar,
  List,
  ListItem,
  ListItemText,
  ListItemIcon
} from '@mui/material';
import {
  Memory as MemoryIcon,
  Storage as DiskIcon,
  Speed as CpuIcon,
  NetworkCheck as NetworkIcon
} from '@mui/icons-material';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  AreaChart,
  Area
} from 'recharts';

const SystemMetrics = ({ systemStatus }) => {
  // Generate sample historical data for charts
  const generateHistoricalData = () => {
    const data = [];
    const now = new Date();
    for (let i = 23; i >= 0; i--) {
      const time = new Date(now - i * 3600000); // Every hour
      data.push({
        time: time.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
        cpu: Math.random() * 30 + 20 + (i > 20 ? Math.random() * 40 : 0),
        memory: Math.random() * 20 + 40 + (i > 15 ? Math.random() * 30 : 0),
        disk: Math.random() * 10 + 75 + (i > 10 ? Math.random() * 15 : 0)
      });
    }
    return data;
  };

  const historicalData = generateHistoricalData();

  if (!systemStatus) {
    return (
      <Card>
        <CardContent>
          <Typography variant="h6" gutterBottom>
            System Metrics
          </Typography>
          <Typography variant="body2" color="text.secondary">
            Loading system metrics...
          </Typography>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          System Metrics
        </Typography>

        {/* Current Metrics */}
        <Grid container spacing={2} sx={{ mb: 3 }}>
          <Grid item xs={6}>
            <Box textAlign="center">
              <Avatar sx={{ bgcolor: 'primary.main', width: 48, height: 48, mx: 'auto', mb: 1 }}>
                <CpuIcon />
              </Avatar>
              <Typography variant="h6" color="primary.main">
                {systemStatus.cpu.usage_percent.toFixed(1)}%
              </Typography>
              <Typography variant="caption" color="text.secondary">
                CPU Usage
              </Typography>
            </Box>
          </Grid>

          <Grid item xs={6}>
            <Box textAlign="center">
              <Avatar sx={{ bgcolor: 'warning.main', width: 48, height: 48, mx: 'auto', mb: 1 }}>
                <MemoryIcon />
              </Avatar>
              <Typography variant="h6" color="warning.main">
                {systemStatus.memory.usage_percent.toFixed(1)}%
              </Typography>
              <Typography variant="caption" color="text.secondary">
                Memory Usage
              </Typography>
            </Box>
          </Grid>

          <Grid item xs={6}>
            <Box textAlign="center">
              <Avatar sx={{ bgcolor: 'info.main', width: 48, height: 48, mx: 'auto', mb: 1 }}>
                <DiskIcon />
              </Avatar>
              <Typography variant="h6" color="info.main">
                {systemStatus.disk.usage_percent.toFixed(1)}%
              </Typography>
              <Typography variant="caption" color="text.secondary">
                Disk Usage
              </Typography>
            </Box>
          </Grid>

          <Grid item xs={6}>
            <Box textAlign="center">
              <Avatar sx={{ bgcolor: 'success.main', width: 48, height: 48, mx: 'auto', mb: 1 }}>
                <NetworkIcon />
              </Avatar>
              <Typography variant="h6" color="success.main">
                Healthy
              </Typography>
              <Typography variant="caption" color="text.secondary">
                Network Status
              </Typography>
            </Box>
          </Grid>
        </Grid>

        {/* CPU Chart */}
        <Box sx={{ mb: 3 }}>
          <Typography variant="subtitle2" gutterBottom>
            CPU Usage Trend
          </Typography>
          <ResponsiveContainer width="100%" height={150}>
            <AreaChart data={historicalData}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
              <XAxis 
                dataKey="time" 
                stroke="#b0bec5" 
                fontSize={10}
                interval={3}
              />
              <YAxis stroke="#b0bec5" fontSize={10} />
              <Tooltip
                contentStyle={{
                  background: 'rgba(21, 25, 50, 0.9)',
                  border: '1px solid rgba(42, 63, 95, 0.5)',
                  borderRadius: '8px',
                }}
              />
              <Area
                type="monotone"
                dataKey="cpu"
                stroke="#00acc1"
                fill="rgba(0, 172, 193, 0.3)"
                strokeWidth={2}
              />
            </AreaChart>
          </ResponsiveContainer>
        </Box>

        {/* Memory Chart */}
        <Box sx={{ mb: 3 }}>
          <Typography variant="subtitle2" gutterBottom>
            Memory Usage Trend
          </Typography>
          <ResponsiveContainer width="100%" height={150}>
            <AreaChart data={historicalData}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.1)" />
              <XAxis 
                dataKey="time" 
                stroke="#b0bec5" 
                fontSize={10}
                interval={3}
              />
              <YAxis stroke="#b0bec5" fontSize={10} />
              <Tooltip
                contentStyle={{
                  background: 'rgba(21, 25, 50, 0.9)',
                  border: '1px solid rgba(42, 63, 95, 0.5)',
                  borderRadius: '8px',
                }}
              />
              <Area
                type="monotone"
                dataKey="memory"
                stroke="#ff9800"
                fill="rgba(255, 152, 0, 0.3)"
                strokeWidth={2}
              />
            </AreaChart>
          </ResponsiveContainer>
        </Box>

        {/* Detailed Status List */}
        <Typography variant="subtitle2" gutterBottom>
          Detailed Status
        </Typography>
        <List dense>
          <ListItem>
            <ListItemIcon>
              <CpuIcon color="primary" />
            </ListItemIcon>
            <ListItemText
              primary="CPU Usage"
              secondary={`${systemStatus.cpu.usage_percent.toFixed(1)}% - Status: ${systemStatus.cpu.status}`}
            />
          </ListItem>
          
          <ListItem>
            <ListItemIcon>
              <MemoryIcon color="warning" />
            </ListItemIcon>
            <ListItemText
              primary="Memory Usage"
              secondary={`${systemStatus.memory.usage_percent.toFixed(1)}% - Available: ${systemStatus.memory.available_gb}GB`}
            />
          </ListItem>
          
          <ListItem>
            <ListItemIcon>
              <DiskIcon color="info" />
            </ListItemIcon>
            <ListItemText
              primary="Disk Usage"
              secondary={`${systemStatus.disk.usage_percent.toFixed(1)}% - Free: ${systemStatus.disk.free_gb}GB`}
            />
          </ListItem>
        </List>
      </CardContent>
    </Card>
  );
};

export default SystemMetrics;
