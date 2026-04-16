
from model.Screen import Screen

class Theatre:

    def __init__(self, theatre_id: str, theatre_name: str):
        self.theatre_id = theatre_id
        self.theatre_name = theatre_name
        self.screens = {}
        
    def addScreen(self, screen_class_obj: Screen):
        self.screens[screen_class_obj.screen_id] = screen_class_obj

    def getScreen(self, screenId: str):
        return self.screens.get(screenId, None)

    def getThreatreId(self):
        return self.theatre_id