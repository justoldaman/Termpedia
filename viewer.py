import sqlite3 as sq

from config_loader import main_config


def inspect_database(db_path: str) -> None:
    """Continuously lists tables and displays contents until the user types 'exit'."""
    conn = sq.connect(db_path)
    try:
        cur = conn.cursor()

        while True:
            # Refresh the table list on every loop
            cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';"
            )
            tables = [row[0] for row in cur.fetchall()]

            if not tables:
                print("No tables found in the database.")
                return

            print("\n" + "=" * 40)
            print("Available tables:")
            for index, table_name in enumerate(tables, start=1):
                print(f"  {index}. {table_name}")

            choice = input(
                "\nEnter table number to view (or 'exit' to quit): "
            ).strip()

            if choice.lower() == "exit":
                print("Exiting database inspector.")
                break

            if not choice.isdigit() or not (1 <= int(choice) <= len(tables)):
                print("Invalid selection. Please enter a valid number or 'exit'.")
                continue

            selected_table = tables[int(choice) - 1]

            # Fetch column names and rows
            cur.execute(f'SELECT * FROM "{selected_table}";')
            columns = [desc[0] for desc in cur.description]
            rows = cur.fetchall()

            print(f"\n--- Contents of '{selected_table}' ({len(rows)} rows) ---")
            print(" | ".join(columns))
            print("-" * 40)

            if not rows:
                print("(Table is empty)")
            else:
                for row in rows:
                    print(" | ".join(str(value) for value in row))

            # Pause before returning to the table list (also accepts 'exit')
            next_action = input(
                "\nPress Enter to view another table (or type 'exit' to quit): "
            ).strip()
            if next_action.lower() == "exit":
                print("Exiting database inspector.")
                break

    except KeyboardInterrupt:
        print("\nExiting database inspector.")
    finally:
        conn.close()


if __name__ == "__main__":
    mconfig = main_config()
    inspect_database(mconfig.db_path)
