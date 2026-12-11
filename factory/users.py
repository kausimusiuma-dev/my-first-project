"""Управление пользователями:  python -m factory.users add <login> [--budget 50]"""
import argparse
import getpass
import hashlib
import hmac
import os

from .config import load_users, save_users


def hash_password(pw: str) -> str:
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 200_000)
    return f"pbkdf2${salt.hex()}${dk.hex()}"


def check_password(username: str, pw: str) -> bool:
    u = load_users().get(username)
    if not u or not u.get("password_hash", "").startswith("pbkdf2$"):
        return False
    _, salt, dk = u["password_hash"].split("$")
    calc = hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt), 200_000)
    return hmac.compare_digest(calc.hex(), dk)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add")
    a.add_argument("login")
    a.add_argument("--budget", type=float, default=50)
    sub.add_parser("list")
    args = p.parse_args()
    users = load_users()
    if args.cmd == "add":
        pw = getpass.getpass("Пароль: ")
        u = users.get(args.login, {"keys": {}})
        u["password_hash"] = hash_password(pw)
        u["monthly_budget_usd"] = args.budget
        users[args.login] = u
        save_users(users)
        print(f"Пользователь {args.login} сохранён. Свои API-ключи можно вписать в users.yaml.")
    else:
        for name, u in users.items():
            print(name, "бюджет:", u.get("monthly_budget_usd"))


if __name__ == "__main__":
    main()
