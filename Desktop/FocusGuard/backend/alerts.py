from plyer import notification

def send_alert(message):
    notification.notify(
        title="FocusGuard Alert",
        message=message,
        timeout=5
    )