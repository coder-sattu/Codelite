import React, { useState, useRef, useEffect } from 'react';
import {
  Box,
  Typography,
  TextField,
  IconButton,
  Paper,
  List,
  ListItem,
  ListItemText,
  Avatar,
  useTheme,
  Fab,
  Button,
  Chip
} from '@mui/material';
import {
  Send as SendIcon,
  SmartToy as BotIcon,
  Person as UserIcon,
  Close as CloseIcon,
  QuestionAnswer as QuestionIcon
} from '@mui/icons-material';
import axios from 'axios';

const API_BASE_URL = 'http://localhost:5001';

const ChatBot = ({ onClose }) => {
  const theme = useTheme();
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "🤖 **Welcome to Agentic AI Assistant!**\n\nI'm your AI-powered log analysis companion. I can help you with:\n\n🔍 **Log Analysis**\n• Understanding detected issues\n• Explaining log patterns\n• Suggesting fixes for problems\n\n📊 **System Insights**\n• Performance metrics analysis\n• Resource usage optimization\n• Troubleshooting guidance\n\n❓ **Ask me anything** about your logs, system performance, or detected issues!\n\nHow can I assist you today?",
      sender: 'bot',
      timestamp: new Date(),
      type: 'welcome'
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);

  const quickQuestions = [
    "What issues were detected in the latest analysis?",
    "Explain the memory leak patterns",
    "How can I fix database saturation?",
    "What's causing the network timeouts?",
    "Show system performance metrics"
  ];

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSendMessage = async () => {
    if (!inputMessage.trim()) return;

    const userMessage = {
      id: messages.length + 1,
      text: inputMessage,
      sender: 'user',
      timestamp: new Date(),
      type: 'query'
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsTyping(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/api/chatbot`, {
        message: inputMessage
      });

      const botMessage = {
        id: messages.length + 2,
        text: response.data.response,
        sender: 'bot',
        timestamp: new Date(),
        type: 'response'
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Failed to send message:', error);
      
      const errorMessage = {
        id: messages.length + 2,
        text: "Sorry, I'm having trouble connecting to the AI service. Please check if the backend is running.",
        sender: 'bot',
        timestamp: new Date(),
        type: 'error'
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsTyping(false);
    }
  };

  const handleQuickQuestion = (question) => {
    setInputMessage(question);
    setTimeout(() => handleSendMessage(), 100);
  };

  const MessageBubble = ({ message }) => {
    const isBot = message.sender === 'bot';
    
    return (
      <ListItem
        sx={{
          flexDirection: 'column',
          alignItems: isBot ? 'flex-start' : 'flex-end',
          p: 1,
        }}
      >
        <Box
          sx={{
            display: 'flex',
            alignItems: 'flex-start',
            maxWidth: '80%',
            flexDirection: isBot ? 'row' : 'row-reverse',
          }}
        >
          <Avatar
            sx={{
              bgcolor: isBot ? 'primary.main' : 'secondary.main',
              width: 32,
              height: 32,
              mx: 1,
            }}
          >
            {isBot ? <BotIcon sx={{ fontSize: 18 }} /> : <UserIcon sx={{ fontSize: 18 }} />}
          </Avatar>
          
          <Paper
            sx={{
              p: 2,
              background: isBot 
                ? 'linear-gradient(145deg, rgba(0, 172, 193, 0.1) 0%, rgba(0, 230, 118, 0.1) 100%)'
                : 'linear-gradient(145deg, rgba(124, 77, 255, 0.1) 0%, rgba(156, 39, 176, 0.1) 100%)',
              border: `1px solid ${isBot ? 'rgba(0, 172, 193, 0.3)' : 'rgba(124, 77, 255, 0.3)'}`,
              borderRadius: 2,
            }}
          >
            <Typography
              variant="body2"
              sx={{ 
                color: 'text.primary',
                whiteSpace: 'pre-line',
                lineHeight: 1.5
              }}
            >
              {message.text}
            </Typography>
            
            <Typography variant="caption" color="text.secondary" sx={{ mt: 1, display: 'block' }}>
              {message.timestamp.toLocaleTimeString()}
            </Typography>
          </Paper>
        </Box>
      </ListItem>
    );
  };

  return (
    <Box sx={{ height: '100%', display: 'flex', flexDirection: 'column' }}>
      {/* Header */}
      <Box sx={{ 
        p: 2, 
        borderBottom: '1px solid rgba(42, 63, 95, 0.3)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between'
      }}>
        <Box sx={{ display: 'flex', alignItems: 'center' }}>
          <Avatar sx={{ bgcolor: 'primary.main', mr: 2, width: 40, height: 40 }}>
            <BotIcon />
          </Avatar>
          <Box>
            <Typography variant="h6" sx={{ fontWeight: 700, color: 'primary.main' }}>
              AI Assistant
            </Typography>
            <Typography variant="caption" color="text.secondary">
              Log Analysis Expert
            </Typography>
          </Box>
        </Box>
        
        <IconButton onClick={onClose} sx={{ color: 'text.secondary' }}>
          <CloseIcon />
        </IconButton>
      </Box>

      {/* Quick Questions */}
      <Box sx={{ p: 2, borderBottom: '1px solid rgba(42, 63, 95, 0.3)' }}>
        <Typography variant="subtitle2" gutterBottom>
          Quick Questions
        </Typography>
        <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
          {quickQuestions.map((question, index) => (
            <Chip
              key={index}
              label={question}
              variant="outlined"
              size="small"
              clickable
              onClick={() => handleQuickQuestion(question)}
              sx={{
                borderColor: 'rgba(0, 172, 193, 0.3)',
                color: 'text.primary',
                '&:hover': {
                  borderColor: 'primary.main',
                  background: 'rgba(0, 172, 193, 0.1)',
                }
              }}
            />
          ))}
        </Box>
      </Box>

      {/* Messages */}
      <Box sx={{ flex: 1, overflowY: 'auto', p: 1 }}>
        <List sx={{ p: 0 }}>
          {messages.map((message) => (
            <MessageBubble key={message.id} message={message} />
          ))}
          
          {isTyping && (
            <ListItem sx={{ flexDirection: 'column', alignItems: 'flex-start' }}>
              <Box sx={{ display: 'flex', alignItems: 'flex-start' }}>
                <Avatar sx={{ bgcolor: 'primary.main', width: 32, height: 32, mr: 1 }}>
                  <BotIcon sx={{ fontSize: 18 }} />
                </Avatar>
                <Paper sx={{ p: 2, background: 'rgba(0, 172, 193, 0.1)' }}>
                  <Box sx={{ display: 'flex', alignItems: 'center' }}>
                    <Typography variant="body2" color="text.secondary">
                      AI is thinking
                    </Typography>
                    <Box sx={{ 
                      width: 20, 
                      height: 20, 
                      ml: 1, 
                      border: '2px solid',
                      borderColor: 'primary.main',
                      borderTopColor: 'transparent',
                      borderRadius: '50%',
                      animation: 'spin 1s linear infinite'
                    }} />
                  </Box>
                </Paper>
              </Box>
            </ListItem>
          )}
        </List>
        <div ref={messagesEndRef} />
      </Box>

      {/* Input */}
      <Box sx={{ p: 2, borderTop: '1px solid rgba(42, 63, 95, 0.3)' }}>
        <Box sx={{ display: 'flex', gap: 1 }}>
          <TextField
            fullWidth
            size="small"
            placeholder="Ask about your logs, system issues, or performance..."
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
            sx={{
              '& .MuiOutlinedInput-root': {
                background: 'rgba(255, 255, 255, 0.05)',
                '&:hover': {
                  background: 'rgba(255, 255, 255, 0.08)',
                },
              },
            }}
          />
          <IconButton
            color="primary"
            onClick={handleSendMessage}
            disabled={!inputMessage.trim() || isTyping}
            sx={{
              background: 'linear-gradient(45deg, #00acc1 0%, #00e676 100%)',
              color: 'white',
              '&:hover': {
                background: 'linear-gradient(45deg, #0097a7 0%, #00c853 100%)',
              },
              '&:disabled': {
                background: 'grey.500',
              }
            }}
          >
            <SendIcon />
          </IconButton>
        </Box>
      </Box>
    </Box>
  );
};

export default ChatBot;
