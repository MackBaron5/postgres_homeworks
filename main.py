import csv
import psycopg2


def load_csv(cursor, filepath, query):
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)  # Пропускаем строку с заголовками
        for row in reader:
            cursor.execute(query, row)


def main():
    conn = psycopg2.connect(
        host="127.0.0.1",
        port=5432,
        dbname="north",
        user="postgres",
        password="your_password",  # <-- Впишите сюда ваш пароль!
        options="-c lc_messages=C",
    )

    try:
        with conn:
            with conn.cursor() as cur:
                # 1. Заполняем таблицу employees (6 столбцов, включая employee_id)
                load_csv(
                    cur,
                    "north_data/employees_data.csv",
                    """
                    INSERT INTO employees (employee_id, first_name, last_name, title, birth_date, notes)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                )

                # 2. Заполняем таблицу customers (3 столбца)
                load_csv(
                    cur,
                    "north_data/customers_data.csv",
                    """
                    INSERT INTO customers (customer_id, company_name, contact_name)
                    VALUES (%s, %s, %s)
                    """,
                )

                # 3. Заполняем таблицу orders (5 столбцов)
                load_csv(
                    cur,
                    "north_data/orders_data.csv",
                    """
                    INSERT INTO orders (order_id, customer_id, employee_id, order_date, ship_city)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                )
        print("Данные успешно загружены!")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
