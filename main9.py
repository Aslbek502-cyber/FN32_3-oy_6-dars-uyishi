users = [
    "ali:ali@gmail.com",
    "vali:valigmail.com",
    "sobir:sobir@yahoo.com",
    "bakir:bakirgmail.com",
    "jalil:jalil@gmail.com"
]
new_users = []

for user in users:
    try:
        ism, email = user.split(":")

        if "@" not in email or "." not in email:
            raise ValueError("xatolik")

        new_users.append(user)

    except ValueError as e:
        print(e)
print(new_users)