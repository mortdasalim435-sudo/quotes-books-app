from kivy.lang import Builder
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock
import requests

Builder.load_file("quotes.kv")

SUPABASE_URL = "https://pbaommrbnicxfieugfsq.supabase.co"
SUPABASE_KEY = "sb_publishable_h-0wfdPsUNRXBUsCvOHW8w_QnNeofiu"

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}"
}


class QuotesScreen(Screen):
    status_message = StringProperty("جاري التحميل...")

    def on_enter(self):
        Clock.schedule_once(lambda dt: self.load_quotes(), 0.3)

    def load_quotes(self):
        try:
            response = requests.get(
                f"{SUPABASE_URL}/rest/v1/quotes?select=*",
                headers=HEADERS,
                timeout=10
            )
            if response.status_code == 200:
                quotes = response.json()
                self.display_quotes(quotes)
            else:
                self.status_message = f"خطأ: {response.status_code}"
        except Exception as e:
            self.status_message = f"فشل الاتصال: {str(e)}"

    def display_quotes(self, quotes):
        container = self.ids.quotes_container
        container.clear_widgets()

        if not quotes:
            self.status_message = "لا توجد اقتباسات بعد"
            return

        self.status_message = ""

        for quote in quotes:
            card = BoxLayout(
                orientation="vertical",
                size_hint_y=None,
                height=120,
                padding=15,
                spacing=5
            )
            label = Label(
                text=quote.get("content", ""),
                font_size=18,
                halign="right",
                valign="middle",
                text_size=(None, None)
            )
            label.bind(size=lambda lbl, size: setattr(lbl, 'text_size', (size[0], None)))
            category_label = Label(
                text=f"القسم: {quote.get('category', '')}",
                font_size=12,
                color=(0.5, 0.5, 0.5, 1),
                size_hint_y=None,
                height=20
            )
            card.add_widget(label)
            card.add_widget(category_label)
            container.add_widget(card)


class QuotesApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(QuotesScreen(name="quotes"))
        return sm


if __name__ == "__main__":
    QuotesApp().run()
