def validate_user_message(message: str) -> bool:
    return bool(message and message.strip())