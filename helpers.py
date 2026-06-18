import random
import string


class Helpers:

    @staticmethod
    def generate_random_string(length=8):
        letters = string.ascii_lowercase + string.digits
        return ''.join(random.choice(letters) for _ in range(length))
