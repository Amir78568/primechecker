from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.12, 0.12, 0.16, 1)

class PrimeChecker(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        layout.add_widget(Label(
            text="Made by AmirAli Azizi",
            font_size=16
        ))

        layout.add_widget(Label(
            text="Prime Number Checker",
            font_size=26
        ))

        self.number_input = TextInput(
            hint_text="Enter an integer",
            multiline=False,
            input_filter="int",
            font_size=22
        )
        layout.add_widget(self.number_input)

        check_button = Button(
            text="CHECK NUMBER",
            font_size=20
        )
        check_button.bind(on_press=self.check_number)
        layout.add_widget(check_button)

        clear_button = Button(
            text="CLEAR",
            font_size=18
        )
        clear_button.bind(on_press=self.clear)
        layout.add_widget(clear_button)

        self.result = Label(text="", font_size=22)
        layout.add_widget(self.result)

        return layout

    def check_number(self, instance):
        value = self.number_input.text.strip()

        if not value:
            self.result.text = "Please enter a number"
            return

        n = int(value)

        if n < 2:
            self.result.text = "Neither prime nor composite"
            self.result.color = (1, 0.7, 0, 1)
            return

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                self.result.text = "Composite number"
                self.result.color = (1, 0.2, 0.2, 1)
                return

        self.result.text = "Prime number"
        self.result.color = (0.2, 1, 0.3, 1)

    def clear(self, instance):
        self.number_input.text = ""
        self.result.text = ""

if __name__ == "__main__":
    PrimeChecker().run()
