# Chess AI

A Python-based Chess AI featuring a graphical web interface, local game simulation, and Discord bot integration. The engine leverages the minimax search algorithm with alpha-beta pruning, dynamic piece-square table evaluations, and custom opening books.

## Features

- **Play Against the AI**: An interactive Flask-based web application to play chess directly in your browser.
- **AI vs. AI Simulation**: Run simulations of the AI playing against itself to observe and test strategies.
- **Minimax Search**: Implements minimax search with alpha-beta pruning for optimized move evaluation.
- **Opening Books**: Utilizes pre-compiled opening moves (`polyglot` books) to fast-track early game play.
- **Discord Bot**: Integration interface to host and play chess games on a Discord server.

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aviral1978/chess_ai.git
   cd chess_ai
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Play Against the AI (Web GUI)
Run the Flask application:
```bash
python app.py
```
This will open a local web server (usually at `http://127.0.0.1:5001`). Type in your move using standard UCI notation (e.g., `e2e4` to move a piece from e2 to e4) and click "Make Human Move".

### 2. Simulate AI vs. AI Match
Watch the AI play against itself:
```bash
python simulate.py
```

### 3. Run the Discord Bot
To run the Discord bot client:
```bash
python discord_bot.py
```
*(Note: Requires a `discord_token.py` file containing your Discord bot token).*

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
