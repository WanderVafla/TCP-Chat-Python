import socket
import threading

from rich.console import Console
from rich.markup import escape

from config import PORT, SERVER_HOST

console = Console()


def handle_thread(conn: socket.socket, addr: tuple[str, int]):
    console.print(f"[green]Connected[/green]: {addr}")
    try:
        while True:
            conn.send(f"[green]Server Connected[/green] ({SERVER_HOST}:{PORT})".encode())
            data = conn.recv(4096)
            if not data:
                break
            user_message = data.decode("utf8")
            console.print(f"[cyan]{addr}[/cyan]: {escape(user_message)}")
    except OSError as e:
        print(e)
    finally:
        conn.close()
        console.print(f"[yellow]Disconnected[/yellow]: {addr}")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serv:
        serv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        serv.bind((SERVER_HOST, PORT))
        serv.listen(5)
        console.clear()
        console.print("Server Started...\n")
        while True:
            conn, addr = serv.accept()
            thread: threading.Thread = threading.Thread(
                target=handle_thread, args=(conn, addr)
            )
            thread.start()


if __name__ == "__main__":
    main()
