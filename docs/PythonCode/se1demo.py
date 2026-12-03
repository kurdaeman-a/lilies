from abc import ABC, abstractmethod
class Observer(ABC):
    @abstractmethod
    def update(self, event):...

class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def notify(self, event):
        for o in self._observers:
            o.update(event)
class Event():
    def __init__(self, title, status="scheduled"):
        super().__init__()
        self.title = title
        self.status = status
    def get_status(self):
        return self.status
    
    def set_status(self, new_status):
        self.status = new_status
        self.notify() 

class EmailObserver(Observer):
    def update(self, event):
        print("[]email", event.title, event.status)

class DashboardObserver(Observer):
    def update(self, event):
        print("[dashboard]", event.title, event.status)


codingclub=Event("Coding Club")
codingclub.attach(EmailObserver())
codingclub.attach(DashboardObserver())

codingclub.set_status("cancelled")