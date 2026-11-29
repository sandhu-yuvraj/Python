import secrets
import string


def generate_password(length: int) -> str:
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    character_groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation,
    ]
    password = [secrets.choice(group) for group in character_groups]
    all_characters = "".join(character_groups)
    password.extend(
        secrets.choice(all_characters) for _ in range(length - len(password))
    )
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    try:
        password_length = int(input("Enter password length (minimum 4): "))
        print(f"Generated password: {generate_password(password_length)}")
    except ValueError as error:
        print(f"Invalid input: {error}")
