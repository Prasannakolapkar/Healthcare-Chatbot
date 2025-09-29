import chat_bot

# If your chat_bot needs an expensive load, do it once here.
# Example:
# if hasattr(chat_bot, 'load_model'):
#     model = chat_bot.load_model()
# else:
#     model = None

# Safe-call helper that tries common function names in chat_bot
def get_reply(text: str) -> str:
    """Return chatbot reply for `text`. Edit the candidate names to match your repo."""
    candidates = [
        'predict_disease', 'predict', 'get_response', 'response_for', 'respond'
    ]
    for name in candidates:
        if hasattr(chat_bot, name):
            fn = getattr(chat_bot, name)
            try:
                # call it — many functions take a single text argument
                return fn(text)
            except TypeError:
                # Tried but signature doesn't match; continue searching
                pass

    # If we didn't find a friendly function, raise a clear error
    raise RuntimeError(
        "chat_bot.py does not expose a single-call function.\n"
        "Please add a function `predict_disease(text)` to chat_bot.py that returns the reply string."
    )
