
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

class NovaApp(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        root.add_widget(Label(
            text="[b]NOVA SENSI PRO[/b]",
            markup=True,
            font_size=28,
            size_hint_y=None,
            height=60
        ))

        scroll = ScrollView()
        profiles = BoxLayout(
            orientation="vertical",
            spacing=12,
            size_hint_y=None
        )
        profiles.bind(minimum_height=profiles.setter("height"))

        try:
            with open("sensi.txt", "r", encoding="utf-8") as file:
                content = file.read()

            entries = content.strip().split("\n\n")

            for number, entry in enumerate(entries, 1):
                profiles.add_widget(Label(
                    text=f"PROFILE {number}\n{entry}",
                    size_hint_y=None,
                    height=180,
                    halign="left",
                    valign="middle"
                ))

        except FileNotFoundError:
            profiles.add_widget(Label(
                text="Sensi pack not found!"
            ))

        scroll.add_widget(profiles)
        root.add_widget(scroll)

        return root

NovaApp().run()

