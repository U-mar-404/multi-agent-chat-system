"""
UI Logger - Handles logging for Streamlit interface
"""

import streamlit as st
from datetime import datetime


class UILogger:
    """
    Logger that sends messages to Streamlit session state
    """
    
    def __init__(self):
        self.enabled = True
    
    def log(self, agent, message):
        """
        Log a message from an agent
        
        Args:
            agent: Name of the agent (e.g., "COORDINATOR", "RESEARCH AGENT")
            message: Log message
        """
        if not self.enabled:
            return
        
        log_entry = {
            'agent': agent,
            'message': message,
            'timestamp': datetime.now().strftime("%H:%M:%S")
        }
        
        # Add to session state logs
        if 'logs' in st.session_state:
            st.session_state.logs.append(log_entry)
        
        # Also print to console for debugging
        print(f"[{agent}] {message}")


class ConsoleLogger:
    """
    Logger for terminal/console output (backward compatibility)
    """
    
    def __init__(self):
        self.enabled = True
    
    def log(self, agent, message):
        """
        Log a message to console
        
        Args:
            agent: Name of the agent
            message: Log message
        """
        if self.enabled:
            print(f"[{agent}] {message}")
