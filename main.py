

from kivy.config import Config
Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '600')
Config.set('graphics', 'resizable', '0')

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from datetime import datetime

from app import Todo, add_task_to_firebase, get_all_tasks_from_firebase, clear_all_tasks_in_firebase

Window.size = (400, 600)

kv = """
<ToDoListScreen>:
    orientation: 'vertical'
    padding: 10
    spacing: 10

    canvas.before:
        Color:
            rgba: 1, 1, 1, 1
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [20]

    BoxLayout:
        size_hint_y: None
        height: '50dp'
        spacing: 10

        Label:
            text: 'ToDoList'
            font_size: '24sp'
            bold: True
            color: 0, 0, 0, 1

        Button:
            text: 'more'
            size_hint_x: None
            width: '50dp'
            background_normal: ''
            background_color: 0.7, 0.7, 0.9, 1
            on_release: root.show_menu()

    BoxLayout:
        orientation: 'horizontal'
        size_hint_y: None
        height: '40dp'
        spacing: 5

        Image:
            source: 'calender.jpg'
            size_hint: None, None
            size: 100,100
            allow_stretch: True
            keep_ratio: True

        BoxLayout:
            orientation: 'vertical'
            id: date_display

            Label:
                id: date_label
                text: 'Date:-'
                color: 0, 0, 0, 1
                font_size: '16sp'
            Label:
                id: day_label
                text: 'Day:-'
                color: 0, 0, 0, 1
                font_size: '16sp'

    GridLayout:
        cols: 4
        size_hint_y: None
        height: '40dp'
        spacing: 2

        Label:
            text: 'Sr.No'
            color: 0, 0, 0, 1
        Label:
            text: 'Task'
            color: 0, 0, 0, 1
        Label:
            text: 'Description'
            color: 0, 0, 0, 1
        Label:
            text: 'Time'
            color: 0, 0, 0, 1

    ScrollView:
        GridLayout:
            id: task_list
            cols: 4
            size_hint_y: None
            height: self.minimum_height
            row_default_height: '40dp'
            spacing: 2

<AddTaskPopup>:
    size_hint: 0.8, 0.5
    title: 'Add New Task'
    BoxLayout:
        orientation: 'vertical'
        padding: 10
        spacing: 10

        Label:
            text: 'Task Name:'
            size_hint_y: None
            height: '30dp'
        TextInput:
            id: task_name
            foreground_color: 0, 0, 0, 1
        Label:
            text: 'Description:'
            size_hint_y: None
            height: '30dp'
        TextInput:
            id: task_desc
            foreground_color: 0, 0, 0, 1

        BoxLayout:
            size_hint_y: None
            height: '50dp'
            spacing: 10

            Button:
                text: 'Cancel'
                on_release: root.dismiss()
            Button:
                text: 'Add'
                on_release: root.add_task()
"""

Builder.load_string(kv)

class AddTaskPopup(Popup):
    def add_task(self):
        task_name = self.ids.task_name.text
        task_desc = self.ids.task_desc.text
        if task_name.strip():
            app = App.get_running_app()
            app.add_new_task(task_name, task_desc)
            self.dismiss()

class ToDoListScreen(BoxLayout):
    def show_menu(self):
        menu = Popup(title='Menu', size_hint=(0.6, 0.3))
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)

        btn_add = Button(text='Add Task', size_hint_y=None, height='50dp')
        btn_add.bind(on_release=lambda x: (self.show_add_task(), menu.dismiss()))

        btn_clear = Button(text='Clear All', size_hint_y=None, height='50dp')
        btn_clear.bind(on_release=lambda x: (self.clear_tasks(), menu.dismiss()))

        content.add_widget(btn_add)
        content.add_widget(btn_clear)
        menu.content = content
        menu.open()

    def show_add_task(self):
        AddTaskPopup().open()

    def clear_tasks(self):
        app = App.get_running_app()
        app.clear_all_tasks()

class ToDoApp(App):
    def build(self):
        self.screen = ToDoListScreen()
        self.update_date_display()
        self.load_existing_tasks()
        return self.screen

    def update_date_display(self):
        now = datetime.now()
        date_str = now.strftime("Date: %d-%m-%Y")
        day_str = now.strftime("Day: %A")

        self.screen.ids.date_label.text = date_str
        self.screen.ids.day_label.text = day_str

    def add_new_task(self, task_name, task_desc):
        now = datetime.now().strftime("%H:%M")
        new_task = Todo(task_name, task_desc, now)

        # First add to Firebase
        add_task_to_firebase(new_task)
        # Then update GUI
        self.add_task_to_gui(new_task)

    def add_task_to_gui(self, task_obj):
        task_list = self.screen.ids.task_list
        serial_no = str(len(task_list.children) // 4 + 1)

        task_list.add_widget(Label(text=serial_no, color=(0, 0, 0, 1)))
        task_list.add_widget(Label(text=task_obj.name, color=(0, 0, 0, 1)))
        task_list.add_widget(Label(text=task_obj.description, color=(0, 0, 0, 1)))
        task_list.add_widget(Label(text=task_obj.timing, color=(0, 0, 0, 1)))

    def load_existing_tasks(self):
        task_list = self.screen.ids.task_list
        tasks = get_all_tasks_from_firebase()

        for index, task in enumerate(tasks, start=1):
            task_list.add_widget(Label(text=str(index), color=(0, 0, 0, 1)))
            task_list.add_widget(Label(text=task.name, color=(0, 0, 0, 1)))
            task_list.add_widget(Label(text=task.description, color=(0, 0, 0, 1)))
            task_list.add_widget(Label(text=task.timing, color=(0, 0, 0, 1)))

    def clear_all_tasks(self):
        clear_all_tasks_in_firebase()
        self.screen.ids.task_list.clear_widgets()

if __name__ == '__main__':
    ToDoApp().run()
