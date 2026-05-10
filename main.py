from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView


class StudentVoiceApp(App):

    def build(self):
        self.user = "User"
        self.layout = BoxLayout(orientation='vertical')
        self.menu()
        return self.layout

    # ---------------- MENU ----------------
    def menu(self):
        self.layout.clear_widgets()

        title = Label(text="Voice of Students", font_size=24)

        btn1 = Button(text="Answer in our words")
        btn2 = Button(text="Learn Maths")
        btn3 = Button(text="Story Writing")
        btn4 = Button(text="Psychology Learning")
        btn5 = Button(text="Magic Chat")

        btn5.bind(on_press=lambda x: self.chat())

        self.layout.add_widget(title)
        self.layout.add_widget(btn1)
        self.layout.add_widget(btn2)
        self.layout.add_widget(btn3)
        self.layout.add_widget(btn4)
        self.layout.add_widget(btn5)

    # ---------------- GLOBAL CHAT ----------------
    def chat(self):
        import requests

        self.layout.clear_widgets()

        FIREBASE_URL = "https://students-voice-b1f90-default-rtdb.firebaseio.com/chat.json"

        # SCROLL
        scroll = ScrollView(size_hint=(1, 0.6))
        box = BoxLayout(orientation='vertical', size_hint_y=None)
        box.bind(minimum_height=box.setter('height'))

        # LOAD MESSAGES
        try:
            data = requests.get(FIREBASE_URL).json()
            if data:
                for msg in data.values():
                    lbl = Label(text=str(msg), size_hint_y=None, height=40)
                    box.add_widget(lbl)
            else:
                box.add_widget(Label(text="No messages yet"))
        except:
            box.add_widget(Label(text="Error loading chat"))

        scroll.add_widget(box)

        # INPUT
        inp = TextInput(size_hint=(1, 0.2))

        # SEND FUNCTION
        def send(instance):
            txt = inp.text.strip()
            if txt != "":
                try:
                    requests.post(FIREBASE_URL, json=f"{self.user}: {txt}")
                    inp.text = ""
                    self.chat()
                except:
                    print("Error sending")

        send_btn = Button(text="SEND", size_hint=(1, 0.1))
        send_btn.bind(on_press=send)

        home_btn = Button(text="HOME", size_hint=(1, 0.1))
        home_btn.bind(on_press=lambda x: self.menu())

        self.layout.add_widget(scroll)
        self.layout.add_widget(inp)
        self.layout.add_widget(send_btn)
        self.layout.add_widget(home_btn)


if __name__ == "__main__":
    StudentVoiceApp().run()