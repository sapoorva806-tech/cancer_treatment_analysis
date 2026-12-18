"""Promote an existing user to ADMIN on startup.

Reads ADMIN_EMAIL from the environment and flips that user's role to ADMIN.
Safe to run repeatedly: it does nothing if the email is unset or unknown, and
never fails the app if the database is unreachable.

Called from the Render Start Command, after `alembic upgrade head`:

    alembic upgrade head && python -m app.scripts.promote_admin && uvicorn ...
"""

import os
import sys


def main() -> int:
    email = (os.environ.get("ADMIN_EMAIL") or "").strip().lower()
    if not email:
        print("[promote_admin] ADMIN_EMAIL not set - skipping.")
        return 0

    try:
        from app.database.session import SessionLocal
        from app.models.user import User, UserRole
    except Exception as exc:  # import-time failure must not break startup
        print(f"[promote_admin] could not import app modules: {exc}")
        return 0

    try:
        db = SessionLocal()
    except Exception as exc:
        print(f"[promote_admin] could not open a database session: {exc}")
        return 0

    try:
        user = db.query(User).filter(User.email == email).first()

        if user is None:
            print(f"[promote_admin] no account found for {email} - register it, then redeploy.")
            return 0

        if user.role == UserRole.ADMIN:
            print(f"[promote_admin] {email} is already an admin.")
            return 0

        user.role = UserRole.ADMIN
        db.commit()
        print(f"[promote_admin] {email} promoted to ADMIN.")
        return 0

    except Exception as exc:
        db.rollback()
        print(f"[promote_admin] failed: {exc}")
        return 0
    finally:
        db.close()


if __name__ == "__main__":
    sys.exit(main())
