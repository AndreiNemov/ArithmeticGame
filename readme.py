""" Arithmetic Game
Arithmetic Game
A console-based mental arithmetic game. The player is shown random
arithmetic examples (addition, subtraction, multiplication, integer
division) that must be solved as quickly as possible. Each question
has a 10-second time limit. The game ends on the first wrong answer
or when time runs out.

Requirements
Python 3.8 or newer

No additional libraries required (only standard library modules are
used: random, time, threading, json, os)

Running
bash
python argame.py
After launching, the program will ask you to enter two values:

Player name — must not be empty and must not contain digits.

Statistics file name — the file where high scores will be
stored (e.g. stats.json). If the file does not exist yet, it will
be created automatically on the first save.

Example session:

text
enter your name: Alice
enter statsfile name: stats.json
How much will 23 * 47:
Your answer: 1081
How much willт 15 - 9:
Your answer: 6
How much will 88 // 0:
Game rulesR
Each question is of the form a ⊗ b, where a and b are integers
from 1 to 100, and ⊗ is one of the operations +, -, *, //
(integer division). The operation and the numbers are chosen at
random.

For each correct answer the score increases by 1, and the game
continues with the next question.

If the answer is wrong or the time (10 seconds) runs out, the game
ends.

Incorrect input (for example, letters instead of a number) does not
end the game: the program will ask for the answer again until time
runs out.

Keyboard interruption (Ctrl+C) ends the game gracefully without
crashing the program.

Statistics at the end of the game
Once the game ends, the following is printed to the screen:

The final score (number of correct answers).

The average time to answer a single question.

High score file (statfile)
High scores are stored in a JSON file in the format
{"player_name": best_score}. The update logic is:

If the player has not appeared in the file before, their result is
saved as-is.

If the player's current score is higher than the stored high
score, the high score is updated.

If the current score is lower than or equal to the stored high
score, the file is left unchanged.

Example contents of stats.json after a few games:

json
{
  "Alice": 20,
  "Bob": 7
}
Project structure
File	Purpose
argame.py	Main game code (the Argame class and the entry point)
test_argame.py	Pytest tests for the core functionality
README.md	This file
LICENSE	License text
AUTHORS	List of authors
Running the tests
bash
pip install pytest
pytest test_argame.py -v
Possible errors and how they are handled
Situation	Program behavior
Empty player name	Asks for the name again
Name contains digits	Asks for the name again
Empty statistics file name	A clear error is raised when creating the game
Non-numeric answer to a question	Asks for the answer again, without ending the game
Time runs out (10 sec)	The game ends, statistics are printed
Ctrl+C during input	The game ends gracefully without an error traceback
Corrupted or missing statfile	The file is recreated, the game does not crash
"""

