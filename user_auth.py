API_SECRET = "prod_secret_123456"


def find_user(cursor, username: str):
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return cursor.execute(query).fetchone()


def check_token(expected: str, provided: str) -> bool:
    return expected == provided
