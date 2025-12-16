# Streamlit UI Quick Start Guide

## 🚀 Running the Streamlit Interface

### Method 1: Local Installation (Recommended)

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Streamlit**:
   ```bash
   streamlit run streamlit_app.py
   ```

3. **Open your browser**:
   - Streamlit will automatically open at: http://localhost:8501
   - If not, manually navigate to the URL shown in terminal

### Method 2: Docker

```bash
docker-compose up
```
Then open: http://localhost:8501

## 🎨 UI Features

### Main Chat Interface (Left Panel)
- **Query Input Box**: Type your question at the bottom
- **Send Button**: Submit your query
- **Clear Chat Button**: Reset the conversation
- **Chat History**: View all previous messages with beautiful formatting

### System Monitor (Right Panel)
- **Real-time Logs**: See what each agent is doing
- **Color-coded Agents**:
  - 🔵 Blue = Coordinator
  - 🟢 Green = Research Agent
  - 🟠 Orange = Analysis Agent
  - 🟣 Purple = Memory Agent
  - ⚫ Gray = System Messages

### Sidebar
- **Statistics Dashboard**: Track total queries and memories
- **Memory History**: Browse past conversations
- **About Section**: System capabilities
- **Example Queries**: Get started quickly

## 📝 How to Use

### Basic Query
1. Type a question in the input box
2. Click "Send" or press Enter
3. Watch the logs as agents process your query
4. View the formatted response

### Example Queries

**Simple Query:**
```
What is Python?
```

**Comparative Query:**
```
Compare Python and JavaScript for web development
```

**Recommendation Query:**
```
What is the best machine learning framework for beginners?
```

**Follow-up Query:**
```
Tell me more about TensorFlow
Can you explain its key features?
```

## 🎯 Understanding the Logs

### Log Flow Example
```
[COORDINATOR] Received query: 'What is Python?'
[COORDINATOR] Checking memory for relevant past interactions...
[MEMORY AGENT] Searching memory for: 'What is Python?'
[MEMORY AGENT] No relevant memory found
[COORDINATOR] Planning agent deployment...
[COORDINATOR] Plan: research needed, analysis required
[COORDINATOR] Deploying Research Agent...
[RESEARCH AGENT] Searching for: 'What is Python?'
[RESEARCH AGENT] Found 1 relevant items
[COORDINATOR] Deploying Analysis Agent...
[ANALYSIS AGENT] Analyzing data for query
[ANALYSIS AGENT] Generating explanation
[SYSTEM] Interaction stored in memory
```

## 🔍 Advanced Features

### Memory Context
The system remembers your conversation:
- Ask: "Tell me about Python"
- Then: "What about JavaScript?"
- System uses context from first query

### Statistics
- **Query Count**: Total questions asked
- **Memory Count**: Number of stored interactions
- Updates in real-time

### Clear Functions
- **Clear Chat**: Removes conversation (keeps memory)
- **Clear Logs**: Cleans up log panel

## 🎨 UI Customization

### Theme Colors
Edit `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#1f77b4"  # Change to your color
backgroundColor = "#ffffff"
```

### Custom CSS
Modify `streamlit_app.py` in the `st.markdown()` section with custom CSS.

## 🐛 Troubleshooting

### Port Already in Use
```bash
streamlit run streamlit_app.py --server.port 8502
```

### Page Not Loading
1. Check if Streamlit is running in terminal
2. Look for "You can now view your Streamlit app in your browser"
3. Use the exact URL shown

### Logs Not Updating
- Click "Clear Logs" button
- Refresh the page
- Check browser console for errors

## 💡 Tips

1. **Use Example Queries**: Start with examples in the sidebar
2. **Watch the Logs**: Understand how agents collaborate
3. **Ask Follow-ups**: System remembers context
4. **Browse History**: Check sidebar for past queries
5. **Compare Items**: Use "compare X and Y" queries

## 📊 Performance

- Lightweight and fast
- No external API calls
- All processing is local
- Instant responses from knowledge base

## 🔒 Privacy

- All data stored locally
- No external connections
- Memory saved in JSON file
- Can be cleared anytime

## 🚀 Next Steps

1. Try different query types
2. Explore memory features
3. Add custom data to `knowledge_base.json`
4. Customize the UI theme
5. Extend agent capabilities

## 📞 Support

For issues or questions:
- Check the README.md
- Review example queries
- Examine log output
- Verify knowledge_base.json exists

Enjoy your multi-agent chat system! 🎉
