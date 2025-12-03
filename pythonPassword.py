import secrets
import string
def password_gen(length=20,
                 use_uppercase= True,
                 use_lowercase= True,
                 use_specialcase= True,
                 use_digit= True):
    if length <= 0:
        raise ValueError(" Not Valid")

    pools = []
    if use_lowercase:
        pools.append(string.ascii_lowercase)
    if use_uppercase:
        pools.append(string.ascii_uppercase)
    if use_specialcase:
        pools.append(string.punctuation)
    if use_digit:
        pools.append(string.digits)

    if not pools:
        raise ValueError(" One char must be present")
    if length < len(pools):
        raise ValueError(len(pools))

    password_chars =[secrets.choice(pool)
    for pool in pools]

    chars = ''.join(pools)
    remaining = length - len(password_chars)
    password_chars += [secrets.choice(chars) for _ in range(remaining)]

    sysrand = secrets.SystemRandom()
    sysrand.shuffle(password_chars)

    return ''.join(password_chars)



print("12-char password:", password_gen(12))
print("8-char (no special):", password_gen(8, use_specialcase=False))