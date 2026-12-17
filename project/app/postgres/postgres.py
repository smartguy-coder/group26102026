import psycopg2

import settings


# with open('main.py') as file:
#     print(file.read())
#     file.seek(5)
#
#     print(file.read())
#
# print(file.read())


with psycopg2.connect(
    dbname=settings.PGDATABASE,
    user=settings.PGUSER,
    password=settings.PGPASSWORD,
    host=settings.PGHOST,
    port=5432
) as connection:
    with connection.cursor() as cursor:
        query_create_table_brands = """
        CREATE TABLE IF NOT EXISTS brands (
        id SERIAL PRIMARY KEY,
        name VARCHAR(75) NOT NULL UNIQUE
        )
        """
        cursor.execute(query_create_table_brands)

        query_create_tables_owners_cars = """
        CREATE TABLE IF NOT EXISTS owners (
        id SERIAL PRIMARY KEY,
        name VARCHAR(25) NOT NULL,
        tin VARCHAR(10)
        );
        
        CREATE TABLE IF NOT EXISTS cars (
        id SERIAL PRIMARY KEY,
        model VARCHAR(20) NOT NULL,
        cost INTEGER,
        brand_id INTEGER REFERENCES brands(id),
        owner_id INTEGER REFERENCES owners(id)
        );
        
        
        """
        cursor.execute(query_create_tables_owners_cars)





print(123)























