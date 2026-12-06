import sqlite3
from pathlib import Path
import shutil


# ==========================================
# DATABASE MIGRATION
# Adds reporter fields without deleting data
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "instance" / "resqai.db"

BACKUP_PATH = (
    BASE_DIR
    / "instance"
    / "resqai_backup_before_migration.db"
)


def migrate_database():

    if not DATABASE_PATH.exists():
        print("ERROR: Database file was not found.")
        print(f"Expected location: {DATABASE_PATH}")
        return

    # Create a backup if it does not already exist.
    if not BACKUP_PATH.exists():
        shutil.copy2(DATABASE_PATH, BACKUP_PATH)
        print(f"Backup created: {BACKUP_PATH}")

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        # Confirm that the emergency_reports table exists.
        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
              AND name = 'emergency_reports'
        """)

        if cursor.fetchone() is None:
            print("ERROR: emergency_reports table was not found.")
            return

        # Read the columns that already exist.
        cursor.execute("PRAGMA table_info(emergency_reports)")

        existing_columns = {
            row[1] for row in cursor.fetchall()
        }

        new_columns = {
            "reporter_name": "VARCHAR(100) NOT NULL DEFAULT ''",
            "reporter_address": "TEXT NOT NULL DEFAULT ''",
            "reporter_email": "VARCHAR(120) NOT NULL DEFAULT ''",
            "reporter_contact": "VARCHAR(30) NOT NULL DEFAULT ''",
            "reporter_occupation": "VARCHAR(100) NOT NULL DEFAULT ''",
        }

        for column_name, column_type in new_columns.items():

            if column_name not in existing_columns:

                sql = (
                    f"ALTER TABLE emergency_reports "
                    f"ADD COLUMN {column_name} {column_type}"
                )

                cursor.execute(sql)

                print(f"Added column: {column_name}")

            else:
                print(f"Already exists: {column_name}")

        connection.commit()

        # Verify the final table structure.
        cursor.execute("PRAGMA table_info(emergency_reports)")

        final_columns = [
            row[1] for row in cursor.fetchall()
        ]

        print("\nMigration completed successfully.")
        print("Emergency report columns verified:")

        for column in new_columns:
            print(f"- {column}: {column in final_columns}")

        print("\nExisting emergency reports have been preserved.")

    except sqlite3.Error as error:
        connection.rollback()
        print(f"Migration failed: {error}")

    finally:
        connection.close()


if __name__ == "__main__":
    migrate_database()