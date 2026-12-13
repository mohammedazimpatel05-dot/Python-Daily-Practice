from werkzeug.security import generate_password_hash, check_password_hash

# 1. Hash a password before saving it to a database
hashed_pw = generate_password_hash("my_secret_password")
print(hashed_pw)
# Output example: scrypt:32768:8:1$...

# 2. Verify the password during login
is_valid = check_password_hash(hashed_pw, "my_secret_password")  # True
is_wrong = check_password_hash(hashed_pw, "wrong_password")      # False
