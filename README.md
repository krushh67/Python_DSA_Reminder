# 🔔 DSA Reminder App

A lightweight Python desktop application that sends a daily reminder at **9:00 PM** to encourage consistent **Data Structures and Algorithms (DSA)** practice.

## 🛠️ Built With

<p align="left">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Plyer-Desktop%20Notifications-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-success?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-Learning%20Project-orange?style=for-the-badge"/>
</p>

---

## ✨ Features

* 🔔 Desktop notification at **9:00 PM** every day
* 💻 Cross-platform desktop notifications
* ⚡ Lightweight and easy to use
* ⏰ Automatic time checking every minute
* 🛑 Prevents duplicate reminders on the same day
* 🐍 Built using Python

---

## 📂 Project Structure

```text
dsa-reminder-app/
│
├── main.py
├── requirements.txt
├── README.md
└── Images/
          ├──Reminder.png
          └──Code.png
```

---

## 🛠️ Technologies Used

| Technology | Purpose                              |
| ---------- | ------------------------------------ |
| Python     | Core programming language            |
| Plyer      | Cross-platform desktop notifications |
| datetime   | Current date and time handling       |
| time       | Scheduling and delays                |

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/<krushh67>/python_dsa_reminder.git
```

### Navigate to the Project

```bash
cd python_dsa_reminder<img width="1912" height="1010" alt="Code" src="https://github.com/user-attachments/assets/b1ce9ba0-c279-4375-8dd4-6af3566d86de" />

```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

---

## ⚙️ How It Works

1. The application starts running in the background.
2. Every minute it checks the current system time.
3. At **9:00 PM**, it displays a desktop notification.
4. A flag ensures that the reminder is shown only once per day.
5. The flag resets automatically for the next day.

---

## 📸 Preview

### Terminal
 
<img width="1912" height="1010" alt="Code" src="https://github.com/user-attachments/assets/a0554d9b-fba6-4141-9c58-5c3953c8aaf0" />

### Desktop Notification

<img width="532" height="235" alt="Reminder" src="https://github.com/user-attachments/assets/abb719a4-87f5-4589-ba63-42dd15bad381" />

---

## 🎯 Future Improvements

* Allow users to customize reminder time.
* Support multiple reminders per day.
* Add a GUI using Tkinter or CustomTkinter.
* Store reminder settings in a configuration file.
* Auto-start with the operating system.
* Add notification sounds.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome. Feel free to fork this repository and submit a pull request.

---

## 📄 License

This project is developed for learning and educational purposes.

---

## 👩‍💻 Author

**Krushnali Patil**

If you found this project useful, don't forget to ⭐ the repository!
