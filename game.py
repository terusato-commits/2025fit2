import pyxel
import random

WIDTH = 256
HEIGHT = 256

GOAL_X = 48
GOAL_Y = 40
GOAL_W = 160
GOAL_H = 60

LEFT = GOAL_X + 20
CENTER = GOAL_X + GOAL_W // 2
RIGHT = GOAL_X + GOAL_W - 20

MAX_KICKS = 5

class App:
    def __init__(self):
        pyxel.init(WIDTH, HEIGHT, title="PK GAME")
        self.reset_game()
        pyxel.run(self.update, self.draw)

    def reset_game(self):
        self.turn = "kick"
        self.phase = "aim"
        self.you = []
        self.cpu = []
        self.result_text = ""
        self.game_over = False
        self.reset_ball()
        self.keeper = CENTER
        self.target = CENTER
        self.timer = 0

    def reset_ball(self):
        self.ball_x = CENTER
        self.ball_y = 180

    def update(self):
        if self.game_over:
            if pyxel.btnp(pyxel.KEY_SPACE):
                self.reset_game()
            return

        if len(self.you) == MAX_KICKS and len(self.cpu) == MAX_KICKS:
            self.finish_game()
            return

        if self.turn == "kick":
            self.update_kick()
        else:
            self.update_keep()

    def update_kick(self):
        if self.phase == "aim":
            self.target = max(LEFT, min(RIGHT, pyxel.mouse_x))
            if pyxel.btnp(pyxel.MOUSE_BUTTON_LEFT):
                self.keeper = random.choice([LEFT, CENTER, RIGHT])
                self.phase = "shoot"

        elif self.phase == "shoot":
            self.ball_y -= 6
            self.ball_x += (self.target - self.ball_x) * 0.1
            if self.ball_y <= GOAL_Y + 20:
                self.you.append("○" if abs(self.target - self.keeper) > 20 else "✕")
                self.phase = "result"
                self.timer = 0

        elif self.phase == "result":
            self.timer += 1
            if self.timer > 30:
                self.reset_ball()
                self.turn = "keep"
                self.phase = "wait"

    def update_keep(self):
        if self.phase == "wait":
            self.timer += 1
            if self.timer > 120:
                self.cpu_target = random.choice([LEFT, CENTER, RIGHT])
                self.phase = "shoot"

        elif self.phase == "shoot":
            if pyxel.btnp(pyxel.KEY_LEFT):
                self.keeper = LEFT
            if pyxel.btnp(pyxel.KEY_RIGHT):
                self.keeper = RIGHT
            if pyxel.btnp(pyxel.KEY_DOWN):
                self.keeper = CENTER

            self.ball_y -= 6
            self.ball_x += (self.cpu_target - self.ball_x) * 0.1
            if self.ball_y <= GOAL_Y + 20:
                self.cpu.append("○" if abs(self.cpu_target - self.keeper) > 20 else "✕")
                self.phase = "result"
                self.timer = 0

        elif self.phase == "result":
            self.timer += 1
            if self.timer > 30:
                self.reset_ball()
                self.turn = "kick"
                self.phase = "aim"

    def finish_game(self):
        you_score = self.you.count("○")
        cpu_score = self.cpu.count("○")
        if you_score > cpu_score:
            self.result_text = "YOU WIN"
        elif you_score < cpu_score:
            self.result_text = "YOU LOSE"
        else:
            self.result_text = "DRAW"
        self.game_over = True

    def draw(self):
        pyxel.cls(3)

        for y in range(HEIGHT):
            pyxel.line(0, y, WIDTH, y, 11 if y % 4 < 2 else 3)

        pyxel.rectb(GOAL_X, GOAL_Y, GOAL_W, GOAL_H, 7)

        pyxel.rect(GOAL_X, GOAL_Y - 22, GOAL_W, 18, 0)
        pyxel.text(GOAL_X + 10, GOAL_Y - 18, "YOU", 7)
        pyxel.text(GOAL_X + GOAL_W - 50, GOAL_Y - 18, "CPU", 7)

        for i, r in enumerate(self.you):
            pyxel.text(GOAL_X + 10 + i * 8, GOAL_Y - 10, r, 8)
        for i, r in enumerate(self.cpu):
            pyxel.text(GOAL_X + GOAL_W - 50 + i * 8, GOAL_Y - 10, r, 8)

        pyxel.rect(self.keeper - 6, GOAL_Y + GOAL_H - 8, 12, 6, 6)

        pyxel.circ(self.ball_x, self.ball_y, 3, 7)

        if self.turn == "kick" and self.phase == "aim":
            pyxel.text(70, 210, "CLICK TO SHOOT", 7)
            pyxel.line(self.target, 200, self.target, 150, 8)

        if self.turn == "keep" and self.phase == "wait":
            pyxel.text(60, 210, "GET READY", 7)

        if self.game_over:
            pyxel.rect(40, 100, 176, 40, 0)
            pyxel.text(100, 110, "GAME SET", 7)
            pyxel.text(100, 122, self.result_text, 8)
            pyxel.text(70, 140, "PRESS SPACE TO RETRY", 7)

App()
