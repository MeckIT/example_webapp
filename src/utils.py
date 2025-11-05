def custom_hello_world(firstname: str, lastname: str) -> str:
    """Generate a custom greeting message.

    Args:
        firstname (str): The user's first name.
        lastname (str): The user's last name.

    Returns:
        str: A greeting message with the user's full name.
    """
    return f"Hello, {firstname} {lastname}!"
