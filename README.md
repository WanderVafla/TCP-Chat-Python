# Python TCP Chat

A small TUI chat over TCP, written in Python. I build it to learn sockets,
the client–server model and terminal UIs with [Rich](https://github.com/Textualize/rich).

## Requirements

- Python 3.15 or newer
- [uv](https://docs.astral.sh/uv/)

## Installation

1. Clone the repository:

   ```sh
   git clone git@github.com:WanderVafla/TCP-Chat-Python.git
   cd TCP-Chat-Python
   ```

2. Install Python 3.15 (skip this step if you already have it):

   ```sh
   uv python install 3.15
   ```

3. Create the virtual environment and install the dependencies:

   ```sh
   uv sync
   ```

## Usage

Start the server in one terminal:

```sh
uv run src/server.py
```

Start a client in another terminal. Open more terminals to add more clients:

```sh
uv run src/client.py
```
