To-Do List App (Python + Tkinter)

a) The most simple desktop to-do list app built with Python and Tkinter.
You can add tasks, view them, mark them as completed and the app automatically 
saves your list in a local text.txt file.

This is my first real Python project, I did a lot of programing in College, but
never touched GUIs and exe files, so this was my first experience with them.

b) Features

- Add new tasks
- View all tasks in a scrollable list, for the busy people
- Complete (remove) tasks
- Tasks are saved to tasks.txt automatically
- Simple and clean GUI
- Packaged into a .exe using PyInstaller

c) Project Structure

/project-folder
│
├── backend.py         # All the code and logic behind the app
├── frontend.py        # Tkinter GUI
├── tasks.txt          # Local storage for tasks
└── README.md          # Project documentation

d) Built as an Executable (.exe)

The app can be packaged on Windows using PyInstaller:

1. Install PyInstaller:
    pip install pyinstaller


2. Build the executable:
    pyinstaller --onefile --windowed frontend.py


3. The compiled app will appear in:
    dist/frontend.exe

e) Final Look
![1.png](1.png)

f) Future Improvements

- Task editing
- Dark mode
- Checkboxes instead of selections
- Due dates and priority colors
- Better UI styling
- JSON-based data storage