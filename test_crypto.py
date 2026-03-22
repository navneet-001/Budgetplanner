from backend.security import get_password_hash

try:
    hash_result = get_password_hash("password123")
    open("error.log", "w", encoding="utf-8").write("Hash successful: " + str(hash_result))
except Exception as e:
    import traceback
    with open("error.log", "w", encoding="utf-8") as f:
        traceback.print_exc(file=f)
