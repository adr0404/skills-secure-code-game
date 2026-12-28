# Welcome to Secure Code Game Season-1/Level-5!

# This is the last level of our first season, good luck!

import os
import secrets
import bcrypt

class Random_generator:

    # generates a random token with a cryptographically secure generator
    def generate_token(self, length=32, alphabet=(
    '0123456789'
    'abcdefghijklmnopqrstuvwxyz'
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    )):
        return ''.join(secrets.choice(alphabet) for _ in range(length))

    # generates salt with the full entropy provided by bcrypt
    def generate_salt(self, rounds=12):
        return bcrypt.gensalt(rounds)

# The name is kept for compatibility. The hash itself is bcrypt, a slow
# algorithm made for passwords, without a fast SHA-256 step in front of it
class SHA256_hasher:

    # bcrypt uses only the first 72 bytes, so longer passwords are refused
    def _encode(self, password):
        encoded = password.encode()
        if len(encoded) > 72:
            raise ValueError('password is too long')
        return encoded

    def password_hash(self, password, salt):
        return bcrypt.hashpw(self._encode(password), salt).decode('ascii')

    def password_verification(self, password, password_hash):
        return bcrypt.checkpw(self._encode(password), password_hash.encode('ascii'))

# Deprecated: MD5 must not protect passwords. The old interface still works,
# but it now creates and verifies bcrypt hashes
class MD5_hasher:

    def password_hash(self, password):
        return SHA256_hasher().password_hash(password, Random_generator().generate_salt())

    def password_verification(self, password, password_hash):
        return SHA256_hasher().password_verification(password, password_hash)

# secrets come from the environment and never from the source code
PRIVATE_KEY = os.environ.get('PRIVATE_KEY')
PUBLIC_KEY = os.environ.get('PUBLIC_KEY')
SECRET_KEY = os.environ.get('SECRET_KEY')
PASSWORD_HASHER = 'SHA256_hasher'


# Contribute new levels to the game in 3 simple steps!
# Read our Contribution Guideline at github.com/skills/secure-code-game/blob/main/CONTRIBUTING.md