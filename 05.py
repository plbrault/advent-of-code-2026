from typing import Callable
from enum import Enum, auto
from math import floor
import re
import sys

class Action(Enum):
    APPEND = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    REPLACE = auto()
    TO_OCTAL = auto()
    ERASE = auto()

class Microwave():
    def __init__(self, button_str_list):
        self._number = 0
        self._previous_numbers = []
        self._buttons : dict[str, Callable] = {}
        self._parse_buttons(button_str_list)

    MAX_NUMBER = 9999

    @property
    def number(self):
        return self._number

    @property
    def buttons(self) -> list[str]:
        return [key for key in self._buttons.keys()]

    def press_button(self, button):
        self._buttons[button](button)

    def undo(self):
        if not self._previous_numbers:
            raise Exception('No operation to undo.')
        self._number = self._previous_numbers.pop()

    def reset(self):
        self._number = 0
        self._previous_numbers = []

    def _update_number(self, new_number):
        self._previous_numbers.append(self.number)
        if new_number <= self.MAX_NUMBER:
            self._number = new_number

    def _append(self, val: str):
        self._update_number(int(str(self.number) + val))

    def _multiply(self, multiplier: int):
        self._update_number(self.number * multiplier)

    def _divide(self, divider: int):
        self._update_number(floor(self.number / divider))

    def _replace(self, old_value: str, new_value: str):
        self._update_number(int(str(self._number).replace(old_value, new_value)))

    def _to_octal(self):
        self._update_number(int(oct(self._number)[2:]))

    def _erase(self):
        if self.number < 10:
            self._update_number(0)
        else:
            self._update_number(int(str(self._number)[:-1]))

    def _parse_buttons(self, button_str_list):
        append_pattern = re.compile("^\\[\\d\\]$")
        multiply_pattern = re.compile("^\\[\\*\\d\\]$")
        divide_pattern = re.compile("^\\[/\\d\\]$")
        replace_pattern = re.compile("^\\[\\d->\\d\\]$")

        for button_str in button_str_list:
            if append_pattern.match(button_str):
                self._buttons[button_str] = lambda pressed_str: self._append(pressed_str[1])
            elif multiply_pattern.match(button_str):
                self._buttons[button_str] = lambda pressed_str: self._multiply(int(pressed_str[2]))
            elif divide_pattern.match(button_str):
                self._buttons[button_str] = lambda pressed_str: self._divide(int(pressed_str[2]))
            elif replace_pattern.match(button_str):
                self._buttons[button_str] = lambda pressed_str: self._replace(pressed_str[1], pressed_str[4])
            elif button_str == '[oct]':
                self._buttons[button_str] = lambda pressed_str: self._to_octal()
            elif button_str == '[bksp]':
                self._buttons[button_str] = lambda pressed_str: self._erase()

def parse_microwave():
    with open('input.txt', 'r') as input_file:
        button_str_list = input_file.read().replace('\n', '').split(' ')
        return Microwave(button_str_list)

microwave = parse_microwave()

##############################
######### PART 1 #############
##############################

reachable_numbers = set()

# Find numbers reachable with a single button press
for button in microwave.buttons:
    microwave.reset()
    microwave.press_button(button)
    reachable_numbers.add(microwave.number)

# Find numbers reachable with 2 button presses
for button1 in microwave.buttons:
    for button2 in microwave.buttons:
        microwave.reset()
        microwave.press_button(button1)
        microwave.press_button(button2)
        reachable_numbers.add(microwave.number)

# Find numbers reachable with 3 button presses
for button1 in microwave.buttons:
    for button2 in microwave.buttons:
        for button3 in microwave.buttons:
            microwave.reset()
            microwave.press_button(button1)
            microwave.press_button(button2)
            microwave.press_button(button3)
            reachable_numbers.add(microwave.number)

print('Solution (part 1):', sum(reachable_numbers))
microwave.reset()

##############################
######### PART 2 #############
##############################

MAX = 9999
reachable_numbers = set()

sys.setrecursionlimit(5000)

def find_numbers_reachable_from_current():
    if microwave.number in reachable_numbers:
        microwave.undo()
        return
    reachable_numbers.add(microwave.number)
    for button in microwave.buttons:
        microwave.press_button(button)
        find_numbers_reachable_from_current()
    if microwave.number > 0:
        microwave.undo()

find_numbers_reachable_from_current()
print('Solution (part 2):', sum(reachable_numbers))
