# 📝 TO-DO List Desktop App

A modern, dark-themed desktop to-do list application built with Python and Tkinter, featuring automatic reminders, data persistence, and a sleek user interface.

## 🌟 Features

- **Dark Theme UI** - Modern dark interface with blue accents and neon styling
- **Data Persistence** - Tasks are automatically saved to `tasks.json` and restored on startup
- **Scrollable Task List** - Handle unlimited tasks with smooth mouse wheel scrolling
- **Automatic Reminders** - Get desktop notifications every hour when you have pending tasks
- **Auto-Remove Completed** - Checked tasks are automatically removed every second
- **Keyboard Shortcuts** - Press Enter to quickly add tasks
- **Responsive Design** - Clean, organized layout with separated sections
- **Cross-Platform Notifications** - Desktop notifications work on Windows, macOS, and Linux
- **Safe Exit** - Proper cleanup and data saving when closing the application

## 🖥️ Screenshots

The application features:
- Header section with title and instructions
- Input field with "Add Task" button and Enter key support
- Scrollable middle section for tasks with checkboxes
- Auto-scroll to bottom when adding new tasks
- Clean separator line
- Bottom quit button with proper app termination

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Dependencies

Install the required package for cross-platform notifications:

```bash
pip install plyer
```

### Download and Run

1. Clone or download this repository
2. Save the code as `todo_list.py` (or any name you prefer)
3. Run the application:

```bash
python todo_list.py
```

## 📖 How to Use

### Adding Tasks
1. Type your task in the input field
2. Click **"Add Task"** button or press **Enter**
3. Your task appears in the scrollable list below with a checkbox
4. Tasks are automatically saved to `tasks.json`

### Managing Tasks
- **Mark Complete**: Click the checkbox next to any task
- **Auto-Remove**: Completed tasks are automatically removed after 1 second
- **Auto-Save**: All changes are saved automatically
- **Scroll**: Use mouse wheel to scroll through your tasks when hovering over the task area
- **Auto-Scroll**: New tasks automatically scroll the list to the bottom

### Notifications
- The app sends desktop notifications every hour if you have pending tasks
- Notifications work across Windows, macOS, and Linux using the `plyer` library
- Fallback to message box if native notifications fail

### Data Persistence
- **Automatic Save**: Tasks are saved to `tasks.json` when you quit the app
- **Automatic Load**: Previously saved tasks are restored when you start the app
- **UTF-8 Support**: Full Unicode support for international characters
- **Error Handling**: Corrupted files are handled gracefully with error messages

### Closing the App
- Click the **"Quit"** button for proper shutdown, or
- Close the window using the **X** button
- Both methods ensure your tasks are saved before closing

## 🛠️ Technical Details

### Architecture
- **GUI Framework**: Tkinter with ttk styling and custom dark theme
- **Threading**: Separate daemon threads for notifications and auto-removal
- **Data Storage**: JSON file format with UTF-8 encoding for persistence
- **Notifications**: Cross-platform desktop notifications via `plyer`
- **Scrolling**: Canvas-based scrollable area with mouse wheel support

### Key Components

```python
# Main sections
├── Header Frame (Title + Instructions)
├── Input Frame (Entry field + Add button)  
├── Scroll Frame (Canvas + Scrollbar + Tasks)
│   ├── Canvas (Scrollable area)
│   ├── Scrollbar (Vertical scrolling)
│   └── Task Frame (Individual checkboxes)
├── Separator (Visual divider)
└── Bottom Frame (Quit button)
```

### Threading Architecture
- **Notification Thread**: Runs every hour (3600 seconds), sends reminders
- **Removal Thread**: Runs every second, removes completed tasks
- **Daemon Threads**: Automatically terminate when main app closes
- **Thread Safety**: Global `stop_thread` flag for clean shutdown

### Data Storage
**File**: `tasks.json`
**Format**:
```json
[
  "Buy groceries",
  "Finish project report",
  "Call dentist"
]
```

## 🎨 Customization

### Colors and Theme
The app uses a modern dark theme:
```python
# Main colors
Background: '#0D1117'  # Dark gray
Task area: '#161B22'   # Slightly lighter gray
Text: White with blue accents
```

### Timing Configuration
You can modify the timing in the code:
```python
# Notification interval (currently 1 hour)
time.sleep(3600)  # Change to desired seconds

# Auto-removal check interval (currently 1 second)
time.sleep(1)     # Change for different responsiveness
```

### Window Configuration
```python
# Window size
win.geometry("1200x800")  # Width x Height

# Font settings
font=("Helvetica", 14)     # Task font
font=("Helvetica", 32)     # Title font
font=("Helvetica", 16)     # Button font
```

## 🐛 Troubleshooting

### Notifications Not Working
- **Windows**: Check if Python is allowed to send notifications in Windows Settings
- **macOS**: Grant notification permissions to Terminal/Python in System Preferences
- **Linux**: Ensure `libnotify-bin` is installed: `sudo apt-get install libnotify-bin`
- **Fallback**: App will show message boxes if native notifications fail

### Tasks Not Saving/Loading
- Check write permissions in the application directory
- Ensure `tasks.json` is not corrupted (delete it to reset)
- Look for error messages in the console output

### App Won't Close Properly
- Always use the "Quit" button instead of forcing closure
- If threads are stuck, check for running Python processes
- The app sets proper cleanup handlers for window close events

### Scrolling Issues
- Ensure you're hovering over the middle task area when scrolling
- Mouse wheel binding is automatic when cursor enters the canvas area
- Try clicking inside the task area first, then scroll

### Performance with Many Tasks
- The app handles hundreds of tasks efficiently
- JSON loading/saving is fast for reasonable task counts
- If experiencing lag, consider reducing auto-removal frequency

## 📋 System Requirements

- **Python**: 3.7+
- **Operating System**: Windows 10+, macOS 10.12+, or Linux
- **RAM**: Minimal usage (< 50MB)
- **Storage**: < 1MB for application + JSON task storage
- **Libraries**: Tkinter (included with Python), plyer (installable via pip)

## 🔧 File Structure

```
project_directory/
│
├── todo_list.py          # Main application file
├── tasks.json            # Auto-generated task storage
└── README.md             # This documentation
```

## 🔮 Future Enhancements

Potential improvements for future versions:
- **Task Categories** - Organize tasks by categories/projects
- **Due Dates** - Add deadline functionality with urgent task highlighting  
- **Priority Levels** - High/Medium/Low priority with color coding
- **Task Notes** - Add detailed descriptions to tasks
- **Export Options** - Export to CSV, PDF, or text formats
- **Search and Filter** - Find specific tasks quickly
- **Multiple Theme Options** - Light theme, custom color schemes
- **System Tray Integration** - Minimize to system tray
- **Task Statistics** - Completion rates and productivity metrics
- **Recurring Tasks** - Daily, weekly, monthly repeating tasks
- **Backup and Sync** - Cloud storage integration
- **Task Templates** - Predefined task lists for common workflows

## 👨‍💻 Author

**Iustin-Alexandru Frățeanu** - *Python Developer*

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs by opening issues
- Suggest new features and improvements
- Submit pull requests with enhancements
- Improve documentation and code comments
- Share usage examples and screenshots

### Development Setup
1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Commit with clear messages: `git commit -m "Add feature description"`
5. Push to your branch: `git push origin feature-name`
6. Submit a pull request

## 📞 Support

If you encounter any issues or have questions:

1. **Check the troubleshooting section** above for common solutions
2. **Search existing issues** in the repository
3. **Create a new issue** with:
   - Detailed description of the problem
   - Steps to reproduce the issue
   - Your operating system and Python version
   - Any error messages or screenshots

## 🔒 Privacy & Data

- **Local Storage**: All data is stored locally in `tasks.json`
- **No Internet Required**: App works completely offline (except for notifications)
- **No Data Collection**: No personal information is transmitted or collected
- **Open Source**: Complete transparency - you can review all code

## ⚡ Performance Tips

- **Startup Time**: App loads instantly with reasonable task counts (< 1000 tasks)
- **Memory Usage**: Very efficient memory usage with Tkinter
- **Battery Impact**: Minimal battery usage due to efficient threading
- **Large Task Lists**: Consider archiving completed tasks periodically

---

**Happy task managing! 📋✨**

*Stay organized, stay productive!*
