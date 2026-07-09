import time
from datetime import datetime
from plyer import notification

def get_reminder_message():
    """Returns the reminder message"""
    return "Time to solve a DSA question! 🚀"

def show_notification(title, message):
    """Display a desktop notification"""
    try:
        notification.notify(
            title=title,
            message=message,
            timeout=5  # Notification will stay for 10 seconds
        )
    except Exception as e:
        print(f"Error showing notification: {e}")
        print(f"[REMINDER] {title}: {message}")

def check_reminder_time():
    """Check if current time is 9 PM (21:00)"""
    current_time = datetime.now()
    return current_time.hour == 21 and current_time.minute == 0

def main():
    """Main reminder app loop"""
    print("Reminder App Started!")
    print("You will get a reminder at 9 PM daily to solve a DSA question.")
    print("Press Ctrl+C to stop the app.\n")
    
    reminder_sent_today = False
    
    while True:
        try:
            current_time = datetime.now()
            
            # Check if it's 9 PM
            if current_time.hour == 21 and current_time.minute >= 0 and current_time.minute < 1:
                if not reminder_sent_today:
                    message = get_reminder_message()
                    print(f"[{current_time.strftime('%Y-%m-%d %H:%M:%S')}] Sending reminder...")
                    show_notification("DSA Reminder", message)
                    reminder_sent_today = True
            
            # Reset the flag after 9 PM passes
            if current_time.hour > 21 or (current_time.hour == 0 and current_time.minute == 0):
                reminder_sent_today = False
            
            # Check every minute
            time.sleep(60)
            
        except KeyboardInterrupt:
            print("\nReminder App Stopped!")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    main()
