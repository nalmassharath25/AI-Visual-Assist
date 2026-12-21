from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.uix.label import Label
import numpy as np
import time
from collections import defaultdict
from plyer import tts  # Android TTS

class OpenWorldMobile(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.running = False
        self.last_spoken = defaultdict(float)
        self.build_ui()
    
    def build_ui(self):
        # START
        btn = Button(text='🚀 START 601 Classes', size_hint=(1,0.15), font_size=28)
        btn.bind(on_press=self.toggle)
        self.add_widget(btn)
        
        self.status = Label(text='OpenWorldBlindAI Mobile', size_hint=(1,0.1))
        self.add_widget(self.status)
        
        self.preview = Label(text='Detection Active...', size_hint=(1,0.75))
        self.add_widget(self.preview)
        
        Clock.schedule_interval(self.update, 1/10)  # 10 FPS
    
    def toggle(self, btn):
        self.running = not self.running
        btn.text = '🛑 STOP' if self.running else '🚀 START'
    
    def open_world_alert(self, label, conf):
        now