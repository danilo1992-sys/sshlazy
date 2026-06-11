from textual.app import App, ComposeResult
from componets.Header import Header


class LazySSH(App):
    """Gestor de conexiones SSH"""

    BINDINGS = [
        ("q", "quit", "Salir"),
        ("d", "delete_connection", "Eliminar conexion"),
        ("a", "add_connection", "Agregar conexion"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()


if __name__ == "__main__":
    app = LazySSH()
    app.run()
