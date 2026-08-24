import random
import time
import threading
import json
import os


class Argame():
    def __init__(self, name, file):
        self.name = name          
        self.file = file          
        self.seconds = 10
        self.count = 0
        self.result = 0
        self.stop_timer = False
        self.extra_time = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, vorname):
        if not vorname:
            raise ValueError("Enter your name")

        if any(char.isdigit() for char in vorname):
            raise ValueError("Name has to be without numbers")
        else:
            self._name = vorname

   
    @property
    def file(self):
        return self._file

    @file.setter
    def file(self, filename):
        if not filename:
            raise ValueError("Enter statsfile name")
        self._file = filename

    def timer_countdown(self):
        for i in range(self.seconds, 0, -1):
            if self.stop_timer:
                break

            self.extra_time.append(i)
            time.sleep(1)

        if not self.stop_timer:
            self.extra_time.append(10)
            m = sum(self.extra_time) // len(self.extra_time)
            print(f"Time is up! average time is {m}")
            self.stop_timer = True
            self.timed_out = True  

    def game(self):
        symbols = ['+', '-', '*', '//']

        num1 = random.randint(1, 100)
        num2 = random.randint(1, 100)
        while num2 == 0:
            num2 = random.randint(1, 100)

        random_symbol = random.choice(symbols)

        self.stop_timer = False
        self.timed_out = False  

        if random_symbol == '+':
            self.result = num1 + num2
        elif random_symbol == '-':
            self.result = num1 - num2
        elif random_symbol == '*':
            self.result = num1 * num2
        elif random_symbol == '//':
            self.result = num1 // num2

        timer_thread = threading.Thread(target=self.timer_countdown)
        timer_thread.daemon = True
        timer_thread.start()

        print(f"How much will {num1} {random_symbol} {num2}:")

        value = None
        while value is None:
            if getattr(self, "timed_out", False):
                break
            try:
                raw = input("Your answer: ")
            except (EOFError, KeyboardInterrupt):
                print("\nThe input is interrupted, we end the game.")
                self.stop_timer = True
                return self.count

            if getattr(self, "timed_out", False):
                break

            try:
                value = int(raw)
            except ValueError:
                print("You need to enter an integer, try again.")

        self.stop_timer = True

        if getattr(self, "timed_out", False) or value is None:
            return self.check_timeout()

        return self.check(value)

    def check(self, value):
        if value == self.result:
            self.count += 1
            return self.game()
        else:
            self.print_stats()
            self.save_highscore()
            return self.count

    def check_timeout(self):
        print("Time's up! The game is over.")
        self.print_stats()
        self.save_highscore()
        return self.count

    def print_stats(self):
        avg = sum(self.extra_time) / len(self.extra_time) if self.extra_time else 0
        print(f"\nPlayer: {self.name}")
        print(f"Score: {self.count}")
        print(f"Average response time: {avg:.2f} sec.")

    def save_highscore(self):
        stats = {}
        if os.path.exists(self.file):
            try:
                with open(self.file, "r", encoding="utf-8") as f:
                    stats = json.load(f)
            except (json.JSONDecodeError, OSError):
                stats = {}

        previous_best = stats.get(self.name, 0)
        if self.count > previous_best:
            stats[self.name] = self.count
            print(f"New record by {self.name}: {self.count}!")
        else:
            print(f"The record has not been broken (the best result: {previous_best}).")

        try:
            with open(self.file, "w", encoding="utf-8") as f:
                json.dump(stats, f, ensure_ascii=False, indent=2)
        except OSError as e:
            print(f"Couldn't save statistics: {e}")


if __name__ == "__main__":
    while True:
        try:
            name = input("Enter your name: ")
            file = input("Enter statsfile name: ")
            g = Argame(name, file)
            break
        except ValueError as e:
            print(e)

    try:
        g.game()
    except KeyboardInterrupt:
        print("\nThe game is interrupted by the user.")
