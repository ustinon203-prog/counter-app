cat << 'EOF' > main.py
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class CounterApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.count = 0

    def build(self):
        root = BoxLayout(orientation="vertical", padding=24, spacing=16)

        self.counter_label = Label(
            text="0",
            font_size="64sp",
            size_hint=(1, 0.55),
        )
        root.add_widget(self.counter_label)

        buttons_row = BoxLayout(
            orientation="horizontal", spacing=12, size_hint=(1, 0.25)
        )

        btn_minus = Button(text="-1", font_size="28sp")
        btn_minus.bind(on_press=self.decrement)

        btn_plus = Button(text="+1", font_size="28sp")
        btn_plus.bind(on_press=self.increment)

        buttons_row.add_widget(btn_minus)
        buttons_row.add_widget(btn_plus)
        root.add_widget(buttons_row)

        btn_reset = Button(
            text="Сбросить", font_size="20sp", size_hint=(1, 0.2)
        )
        btn_reset.bind(on_press=self.reset)
        root.add_widget(btn_reset)

        return root

    def increment(self, instance):
        self.count += 1
        self.counter_label.text = str(self.count)

    def decrement(self, instance):
        self.count -= 1
        self.counter_label.text = str(self.count)

    def reset(self, instance):
        self.count = 0
        self.counter_label.text = "0"


if __name__ == "__main__":
    CounterApp().run()
EOF
