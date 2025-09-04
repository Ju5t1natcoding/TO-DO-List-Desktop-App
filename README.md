# 📝 TO-DO List Desktop App

A modern, dark-themed desktop to-do list application built with Python and Tkinter, featuring automatic reminders and a sleek user interface.

## 🌟 Features

- **Dark Theme UI** - Modern dark interface with blue accents
- **Scrollable Task List** - Handle unlimited tasks with smooth scrolling
- **Automatic Reminders** - Get desktop notifications every hour
- **Auto-Remove Completed** - Checked tasks are automatically removed every second
- **Keyboard Shortcuts** - Press Enter to quickly add tasks
- **Responsive Design** - Clean, organized layout with separated sections
- **Cross-Platform** - Works on Windows, macOS, and Linux

## 🖥️ Screenshots

The application features:
- Header section with title and instructions
- Input field with "Add Task" button
- Scrollable middle section for tasks
- Clean separator line
- Bottom quit button

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Dependencies

Install the required package:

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
2. Click "Add Task" button or press **Enter**
3. Your task appears in the scrollable list below

### Managing Tasks
- **Mark Complete**: Click the checkbox next to any task
- **Auto-Remove**: Completed tasks are automatically removed after 1 second
- **Scroll**: Use mouse wheel to scroll through your tasks

### Notifications
- The app sends desktop notifications every hour if you have pending tasks
- Notifications work across Windows, macOS, and Linux

### Closing the App
- Click the **"Quit"** button, or
- Close the window using the **X** button

## 🛠️ Technical Details

### Architecture
- **GUI Framework**: Tkinter with ttk styling
- **Threading**: Separate threads for notifications and auto-removal
- **Notifications**: Cross-platform desktop notifications via `plyer`
- **Scrolling**: Canvas-based scrollable area with mouse wheel support

### Key Components

```python
# Main sections
├── Header Frame (Title + Instructions)
├── Input Frame (Entry field + Add button)  
├── Scroll Frame (Canvas + Scrollbar + Tasks)
├── Separator (Visual divider)
└── Bottom Frame (Quit button)
```

### Threading
- **Notification Thread**: Runs every hour, sends reminders
- **Removal Thread**: Runs every second, removes completed tasks
- **Daemon Threads**: Automatically close when main app closes

## 🎨 Customization

### Colors
The app uses a dark theme with these colors:
- Background: `#0D1117` (Dark gray)
- Task area: `#161B22` (Slightly lighter)
- Text: White/Blue accents

### Timing
You can modify the timing in the code:
- **Reminders**: Change `time.sleep(3600)` (currently 1 hour)
- **Auto-removal**: Change `time.sleep(1)` (currently 1 second)

### Window Size
Default size is 1200x800. Modify this line:
```python
win.geometry("1200x800")
```

## 🐛 Troubleshooting

### Notifications Not Working
- **Windows**: Check if Python is allowed to send notifications in Windows Settings
- **macOS**: Grant notification permissions to Terminal/Python
- **Linux**: Ensure `libnotify` is installed

### App Won't Close Properly
- Always use the "Quit" button instead of forcing closure
- If stuck, check for running Python processes

### Scrolling Issues
- Ensure you're scrolling over the middle task area
- Mouse wheel should work automatically when hovering over the task list

## 📋 Requirements

- **Python**: 3.7+
- **OS**: Windows 10+, macOS 10.12+, or Linux
- **RAM**: Minimal (< 50MB)
- **Storage**: < 1MB

## 🔮 Future Enhancements

Potential improvements for future versions:
- Save tasks to file (persistence)
- Task categories and priorities  
- Due dates and advanced reminders
- Export tasks to different formats
- Task search and filtering
- Multiple theme options
- System tray integration

## 👨‍💻 Author

**Iustin-Alexandru Frățeanu**

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Feel free to:
- Report bugs by opening issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Look for similar issues in the repository
3. Create a new issue with detailed description

---

**Happy task managing! 📋✨**
