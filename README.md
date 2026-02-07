# First Character - Nova AI

A Ren'Py visual novel project featuring an interactive AI character named Nova.

## Overview

First Character is a visual novel experience where you can chat with Nova, a sarcastic AI robot who lives inside a computer. The project integrates with local AI models (via Ollama) to provide dynamic, responsive conversations.

## Features

- **Interactive Chat System**: Type messages to Nova and receive AI-powered responses
- **Character Expressions**: Nova has different visual states (normal, thinking)
- **Local AI Integration**: Uses Ollama for offline AI responses
- **Conversation History**: Maintains context throughout the conversation

## Requirements

- Ren'Py SDK (8.0.3 or later)
- Ollama with Llama3 model installed
- Python 3.8+ (for Ren'Py)

## Setup

1. **Install Ollama**:
   ```bash
   # Install Ollama (follow instructions at https://ollama.ai)
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

2. **Pull the AI Model**:
   ```bash
   ollama pull llama3
   ```

3. **Start Ollama Server**:
   ```bash
   ollama serve
   ```

4. **Run the Project**:
   - Open the project in Ren'Py
   - Launch the game

## Configuration

AI settings can be modified in `game/ai_logic.rpy`:

```python
AI_ENDPOINT = "http://localhost:11434/api/chat"  # Ollama endpoint
AI_KEY = ""                                      # API key (empty for Ollama)
AI_MODEL = "llama3"                              # Model name
```

## Project Structure

```
firstcharacter/
├── game/
│   ├── script.rpy          # Main game logic and conversation flow
│   ├── ai_logic.rpy        # AI integration and API calls
│   ├── options.rpy         # Game configuration
│   ├── gui.rpy            # Graphical user interface
│   ├── screens.rpy        # Custom screens
│   └── images/            # Character assets
└── README.md
```

## Gameplay

1. Launch the game to see Nova appear in the terminal interface
2. Type messages to chat with Nova
3. Type "exit" or press Enter with empty input to quit
4. Nova maintains conversation context and responds with sarcastic AI personality

## Character Assets

The game expects character images in the `game/images/` directory:
- `nova_normal.png` - Default Nova expression
- `nova_thinking.png` - Nova thinking expression

## Troubleshooting

- **AI Not Responding**: Ensure Ollama is running and the model is installed
- **Connection Errors**: Check that Ollama is serving on `localhost:11434`
- **Missing Images**: Add character images to the `game/images/` folder

## License

This project is for educational and personal use.
