class Feedback:
    
    """feedback submitted by a customer"""
    
# here we have added message too, but in our class it does not contain that from part A.
    def __init__(self,feedback_id, message):
        self._feedback_id = feedback_id
        self._message = message

    """Display the feedback id and message"""

    def display_feedback(self):
        print(f"Feedback ID : {self._feedback_id}")
        print(f"Message : {self._message}")   
        
    
    def update_feedback(self, message):
         self._message = message        
        
feedback1 = Feedback(101, "I like your website design:)")     
feedback1.display_feedback()   

feedback1.update_feedback("I like your website design, but it can be improved.")
feedback1.display_feedback()