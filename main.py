from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Ellipse, Rectangle
from kivy.clock import Clock
from kivy.core.window import Window
import random

class Flappy(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bird_y = 300
        self.velocity = 0
        self.pipe_x = 400
        self.gap_y = 300
        self.score = 0
        self.game_over = False
        Clock.schedule_interval(self.update, 1/60)

    def on_touch_down(self, touch):
        if self.game_over:
            self.bird_y = 300
            self.velocity = 0
            self.pipe_x = Window.width
            self.score = 0
            self.game_over = False
        else:
            self.velocity = 9
        return True

    def update(self, dt):
        if not self.game_over:
            self.velocity -= 0.5
            self.bird_y += self.velocity
            self.pipe_x -= 4
            if self.pipe_x < -70:
                self.pipe_x = Window.width
                self.gap_y = random.randint(200, Window.height-200)
                self.score += 1
            if self.bird_y < 0 or self.bird_y > Window.height-40:
                self.game_over = True
            if 80 < self.pipe_x + 70 and 120 > self.pipe_x:
                if self.bird_y < self.gap_y - 100 or self.bird_y + 40 > self.gap_y + 100:
                    self.game_over = True
        self.canvas.clear()
        with self.canvas:
            Color(0.53, 0.81, 0.92)
            Rectangle(pos=(0,0), size=Window.size)
            Color(0, 0.7, 0)
            Rectangle(pos=(self.pipe_x, 0), size=(70, self.gap_y-100))
            Rectangle(pos=(self.pipe_x, self.gap_y+100), size=(70, Window.height))
            Color(0, 0, 0)
            Ellipse(pos=(80, self.bird_y), size=(40, 40))
            Color(1, 0.55, 0)
            Ellipse(pos=(85, self.bird_y+10), size=(25, 15))

class FlappyApp(App):
    def build(self):
        return Flappy()

FlappyApp().run()
