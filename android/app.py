from kivy.app import App
from kivy.uix.label import Label

class TasksApp(App):
    def build(self):
        return Label(text="Welcome to SKC's Android Tasks App 🚀")

if __name__ == '__main__':
    TasksApp().run()