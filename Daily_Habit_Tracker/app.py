# ---------------- WINDOW CONFIG (MUST BE FIRST) ---------------- #
from kivy.config import Config
Config.set("graphics", "width", "420")
Config.set("graphics", "height", "780")

# ---------------- KIVY / KIVYMD IMPORTS ---------------- #
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.slider import MDSlider
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.card import MDCard

# ---------------- PROJECT IMPORTS ---------------- #
from database import create_tables, save_task
from analytics import show_weekly_trend
from export import export_csv
from insights import generate_insights


# ---------------- TASK GROUPING ---------------- #
TASK_GROUPS = {
    "🧠 Productivity": [
        "AI/ML Course",
        "Problem Solving",
        "Office Work",
        "New Skill – Music 🎵",
        "New Skill – Photography 📸"
    ],
    "💪 Health & Lifestyle": [
        "Gym",
        "Run 🏃",
        "Meditation / Yoga",
        "Healthy Diet",
        "Meals per Day",
        "Water Intake"
    ],
    "🎯 Personal": [
        "Book Reading",
        "Fun Time",
        "Good Music (Listening)",
        "Sleep Routine"
    ]
}


# ---------------- TASK CARD ---------------- #
class TaskCard(MDCard):
    def __init__(self, task_name, **kwargs):
        super().__init__(
            orientation="vertical",
            size_hint_y=None,
            height=120,
            radius=[16],
            elevation=3,
            padding=12,
            spacing=8,
            **kwargs
        )

        self.task = task_name

        # Top Row (Task + Score + Slider)
        top = MDBoxLayout(orientation="horizontal", spacing=10)

        self.task_label = MDLabel(
            text=task_name,
            font_style="Subtitle1",
            size_hint_x=0.6
        )

        self.score_label = MDLabel(
            text="5 / 10",
            halign="center",
            size_hint_x=0.2
        )

        self.slider = MDSlider(
            min=0,
            max=10,
            value=5,
            size_hint_x=0.2
        )
        self.slider.bind(value=self.update_score)

        top.add_widget(self.task_label)
        top.add_widget(self.score_label)
        top.add_widget(self.slider)

        # Notes
        self.notes = MDTextField(
            hint_text="Notes (optional)",
            mode="rectangle",
            size_hint_y=None,
            height=36
        )

        self.add_widget(top)
        self.add_widget(self.notes)

    def update_score(self, instance, value):
        self.score_label.text = f"{int(value)} / 10"


# ---------------- MAIN APP ---------------- #
class HabitApp(MDApp):

    def build(self):
        self.theme_cls.primary_palette = "Indigo"
        self.theme_cls.theme_style = "Light"

        create_tables()

        root = MDBoxLayout(orientation="vertical")

        # Header
        root.add_widget(
            MDLabel(
                text="📊 Daily Habit Tracker",
                halign="center",
                font_style="H5",
                size_hint_y=None,
                height=60
            )
        )

        # Scrollable Content
        scroll = MDScrollView()
        content = MDBoxLayout(
            orientation="vertical",
            padding=12,
            spacing=16,
            size_hint_y=None
        )
        content.bind(minimum_height=content.setter("height"))

        self.cards = []

        for group_name, tasks in TASK_GROUPS.items():
            section = self.build_section(group_name, tasks)
            content.add_widget(section)

        scroll.add_widget(content)
        root.add_widget(scroll)

        # Action Buttons
        buttons = MDBoxLayout(
            orientation="vertical",
            spacing=10,
            padding=12,
            size_hint_y=None,
            height=260
        )

        buttons.add_widget(MDRaisedButton(
            text="💾 Save Day",
            on_release=self.save_day
        ))

        buttons.add_widget(MDRaisedButton(
            text="📈 Weekly Analytics",
            on_release=lambda x: show_weekly_trend()
        ))

        buttons.add_widget(MDRaisedButton(
            text="📄 Export CSV",
            on_release=lambda x: export_csv()
        ))

        buttons.add_widget(MDRaisedButton(
            text="🤖 AI Insights",
            on_release=self.show_insights
        ))

        root.add_widget(buttons)

        return root

    # ---------------- SECTION BUILDER ---------------- #
    def build_section(self, title, tasks):
        section = MDCard(
            orientation="vertical",
            padding=12,
            spacing=12,
            radius=[20],
            elevation=4,
            size_hint_y=None
        )
        section.bind(minimum_height=section.setter("height"))

        section.add_widget(
            MDLabel(
                text=title,
                font_style="H6",
                theme_text_color="Primary",
                size_hint_y=None,
                height=36
            )
        )

        for task in tasks:
            card = TaskCard(task)
            self.cards.append(card)
            section.add_widget(card)

        return section

    # ---------------- SAVE DATA ---------------- #
    def save_day(self, instance):
        for card in self.cards:
            save_task(
                task=card.task,
                score=int(card.slider.value),
                notes=card.notes.text,
                mood="🙂"
            )

        MDDialog(
            title="Saved",
            text="✅ Daily habits saved successfully!"
        ).open()

    # ---------------- AI INSIGHTS ---------------- #
    def show_insights(self, instance):
        insights = generate_insights()
        MDDialog(
            title="🤖 AI Insights",
            text="\n\n".join(insights)
        ).open()


# ---------------- RUN APP ---------------- #
if __name__ == "__main__":
    HabitApp().run()