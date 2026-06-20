import bcrypt

class HashService:
    def hash_password(
            self, 
            password: str
        ):
        return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    def check_password(
            self, 
            password: str, 
            hashed_password: str
            ):
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode("utf-8"))