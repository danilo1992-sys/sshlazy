from textual.reactive import Reactive
from textual.widgets import Header as TextualHeader


class Header(TextualHeader):
    icon: Reactive[str] = Reactive("o")
