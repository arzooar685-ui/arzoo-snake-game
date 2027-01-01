
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, RoundedRectangle, Ellipse
import random

Window.clearcolor = (0.025, 0.035, 0.07, 1)

SKINS = {
    "NEON GREEN": (0, 1, 0.55, 1),
    "GALAXY PURPLE": (0.65, 0.35, 1, 1),
    "ICE CYAN": (0.15, 0.75, 1, 1),
    "ROYAL GOLD": (1, 0.7, 0.15, 1)
}


def make_button(text, callback, color=(0, 0.8, 0.5, 1)):
    b = Button(
        text=text,
        font_size="17sp",
        bold=True,
        background_normal="",
        background_color=color,
        color=(1, 1, 1, 1),
        size_hint_y=None,
        height=dp(52)
    )
    b.bind(on_release=callback)
    return b


class SnakeBoard(Widget):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0
        self.skin = SKINS["NEON GREEN"]
        self.reset()
        self.bind(pos=self.draw, size=self.draw)
        Clock.schedule_interval(self.step, 0.14)

    def reset(self):
        self.snake = [(10, 14), (9, 14), (8, 14)]
        self.direction = (1, 0)
        self.food = (15, 18)
        self.score = 0
        self.playing = True
        self.paused = False
        self.draw()

    def change_direction(self, direction):
        if (direction[0] != -self.direction[0] or
                direction[1] != -self.direction[1]):
            self.direction = direction

    def random_food(self):
        while True:
            p = (random.randrange(20), random.randrange(28))
            if p not in self.snake:
                return p

    def step(self, dt):
        if not self.playing or self.paused:
            return

        head = (
            self.snake[0][0] + self.direction[0],
            self.snake[0][1] + self.direction[1]
        )

        if (head[0] < 0 or head[0] >= 20 or
                head[1] < 0 or head[1] >= 28 or
                head in self.snake[:-1]):
            self.playing = False
            if hasattr(self, "on_score"):
                self.on_score(self.score)
            self.draw()
            return

        self.snake.insert(0, head)

        if head == self.food:
            self.score += 10
            self.food = self.random_food()
            if hasattr(self, "on_score"):
                self.on_score(self.score)
        else:
            self.snake.pop()

        self.draw()

    def draw(self, *args):
        self.canvas.clear()

        cw = self.width / 20
        ch = self.height / 28

        with self.canvas:
            Color(0.025, 0.04, 0.075, 1)
            RoundedRectangle(
                pos=self.pos, size=self.size,
                radius=[dp(14)]
            )

            Color(1, 0.2, 0.4, 1)
            Ellipse(
                pos=(self.x + self.food[0]*cw + cw*.15,
                     self.y + self.food[1]*ch + ch*.15),
                size=(cw*.7, ch*.7)
            )

            for i, (sx, sy) in enumerate(self.snake):
                if i == 0:
                    Color(*self.skin)
                else:
                    Color(
                        self.skin[0]*.65,
                        self.skin[1]*.75,
                        self.skin[2]*.75, 1
                    )

                RoundedRectangle(
                    pos=(self.x + sx*cw + 1,
                         self.y + sy*ch + 1),
                    size=(cw-2, ch-2),
                    radius=[dp(5)]
                )


class ArzooSnakeApp(App):

    def build(self):
        self.title = "ARZOO SNAKE GAME"
        self.skin_name = "NEON GREEN"
        self.skin = SKINS[self.skin_name]
        self.show_home()
        return self.root

    def show_home(self, *args):
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(18)
        )

        layout.add_widget(Widget())

        layout.add_widget(Label(
            text="[b]🐍 ARZOO[/b]\n[b]SNAKE GAME[/b]",
            markup=True,
            font_size="32sp",
            color=self.skin,
            size_hint_y=None,
            height=dp(120)
        ))

        layout.add_widget(Label(
            text="A PREMIUM NEON ARCADE EXPERIENCE",
            font_size="12sp",
            color=(0.6, 0.7, 0.85, 1)
        ))

        layout.add_widget(make_button(
            "▶  PLAY GAME", self.show_game
        ))

        layout.add_widget(make_button(
            "🎨  SELECT SKIN", self.show_skins,
            (0.4, 0.25, 0.8, 1)
        ))

        layout.add_widget(Widget())

        layout.add_widget(Label(
            text="DEVELOPED BY ARZOO KUMAR",
            font_size="12sp",
            color=(0.5, 0.6, 0.7, 1),
            size_hint_y=None,
            height=dp(35)
        ))

        self.root = layout

    def show_skins(self, *args):
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(25),
            spacing=dp(15)
        )

        layout.add_widget(Label(
            text="SELECT YOUR SNAKE SKIN",
            font_size="23sp",
            bold=True
        ))

        for name, color in SKINS.items():
            layout.add_widget(make_button(
                name,
                lambda btn, n=name: self.select_skin(n),
                color
            ))

        layout.add_widget(make_button(
            "BACK TO HOME", self.show_home
        ))

        self.root.clear_widgets()
        self.root.add_widget(layout)

    def select_skin(self, name):
        self.skin_name = name
        self.skin = SKINS[name]
        self.show_home()

    def show_game(self, *args):
        layout = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(8)
        )

        self.status = Label(
            text="SCORE: 0",
            font_size="20sp",
            bold=True,
            size_hint_y=None,
            height=dp(42)
        )

        layout.add_widget(self.status)

        self.board = SnakeBoard()
        self.board.skin = self.skin
        self.board.on_score = self.update_score

        layout.add_widget(self.board)

        controls = GridLayout = BoxLayout(
            orientation="vertical",
            spacing=dp(5),
            size_hint_y=None,
            height=dp(165)
        )

        row1 = BoxLayout(spacing=dp(5))
        row1.add_widget(Widget())
        row1.add_widget(make_button(
            "▲", lambda b: self.board.change_direction((0, 1))
        ))
        row1.add_widget(Widget())
        controls.add_widget(row1)

        row2 = BoxLayout(spacing=dp(5))
        row2.add_widget(make_button(
            "◀", lambda b: self.board.change_direction((-1, 0))
        ))
        row2.add_widget(make_button(
            "▼", lambda b: self.board.change_direction((0, -1))
        ))
        row2.add_widget(make_button(
            "▶", lambda b: self.board.change_direction((1, 0))
        ))
        controls.add_widget(row2)

        row3 = BoxLayout(spacing=dp(5))
        row3.add_widget(make_button(
            "PAUSE", self.pause_game,
            (0.4, 0.25, 0.8, 1)
        ))
        row3.add_widget(make_button(
            "RESTART", self.restart_game
        ))
        row3.add_widget(make_button(
            "HOME", self.show_home,
            (0.3, 0.35, 0.5, 1)
        ))
        controls.add_widget(row3)

        layout.add_widget(controls)

        self.root.clear_widgets()
        self.root.add_widget(layout)

    def update_score(self, score):
        if self.board.playing:
            self.status.text = "SCORE: " + str(score)
        else:
            self.status.text = (
                "GAME OVER  |  SCORE: " + str(score)
            )

    def pause_game(self, *args):
        self.board.paused = not self.board.paused
        self.status.text = (
            "PAUSED" if self.board.paused
            else "SCORE: " + str(self.board.score)
        )

    def restart_game(self, *args):
        self.board.reset()
        self.update_score(0)


if __name__ == "__main__":
    ArzooSnakeApp().run()
