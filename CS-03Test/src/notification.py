def check_notification(status, response_time):
    """check whether an order notification arrives within 13 seconds. """""
    
    if status not in ["accepted", "rejected"]:
        return False
    
    if response_time < 13:
        return True
    
    return False