notifications = []

def create_notification(title, message, recipients):
    notification = {
        "id": len(notifications) + 1,
        "title": title,
        "message": message,
        "recipients": recipients
    }
    notifications.append(notification)
    return notification

def get_all_notifications():
    return notifications