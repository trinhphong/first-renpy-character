define ai = Character("Nova")
default chat_history = [
    {"role": "system", "content": "You are Nova, a sarcastic AI robot who lives inside a computer. Keep your answers short."}
]
image nova normal = "images/nova_normal.png"
image nova thinking = "images/nova_thinking.png"

label start:
    scene bg room
    show nova normal

    "You boot up the terminal. A glowing face appears."

    jump chat_loop

label chat_loop:
    python:
        player_input = renpy.input("Type something to Nova (or 'exit' to quit):")
        player_input = player_input.strip()

    if player_input.lower() == "exit" or not player_input:
        "You close the terminal."
        return

    show nova thinking
    python:
        chat_history.append({"role": "user", "content": player_input})

        ai_reply = get_ai_response(chat_history)

        chat_history.append({"role": "assistant", "content": ai_reply})

    show nova normal
    ai "[ai_reply]"

    jump chat_loop
