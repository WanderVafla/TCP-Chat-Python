import socket
import threading

from rich.console import Console

console = Console()

# TODO: if server ne rependre pas = exception!


def handle_connection_thread(ip: str, port: int):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
            client.connect((ip, port))
            console.clear()
            while True:
                reply = client.recv(4096)
                if not reply:
                    console.print("[yellow]Server closed the connection[/yellow]")
                    break

                console.print(reply.decode())
                message = console.input("[cyan]Send to Server[cyan]: ")
                client.send(f"{message}".encode())
    except OSError as e:
        console.print(f"[red]Connection error:[/red] {e}")


def main():
    thread: threading.Thread = threading.Thread(
        target=handle_connection_thread, args=("localhost", 8080)
    )
    thread.start()


if __name__ == "__main__":
    main()
