import sqlite3
from typing import Any, Dict, List


class DBManager:
    def __init__(self, db_path: str = "warehouse_variant4.db"):
        self.db_path = db_path
        self.init_database()

    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def init_database(self):
        """Создание 3 связанных таблиц и наполнение тестовыми данными (Вариант 4)"""
        with self._get_connection() as conn:
            cur = conn.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS suppliers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    supplier_name TEXT NOT NULL UNIQUE,
                    phone TEXT NOT NULL
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS storage_zones (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    zone_name TEXT NOT NULL UNIQUE,
                    rack_number TEXT NOT NULL
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    article TEXT NOT NULL UNIQUE,
                    title TEXT NOT NULL,
                    supplier_id INTEGER NOT NULL REFERENCES suppliers(id) ON DELETE RESTRICT,
                    zone_id INTEGER NOT NULL REFERENCES storage_zones(id) ON DELETE RESTRICT,
                    price REAL NOT NULL DEFAULT 0.0,
                    quantity INTEGER NOT NULL DEFAULT 0
                );
            """)

            # Наполнение справочника поставщиков (5 записей)
            cur.execute("SELECT COUNT(*) FROM suppliers;")
            if cur.fetchone()[0] == 0:
                cur.executemany(
                    "INSERT INTO suppliers (supplier_name, phone) VALUES (?, ?);",
                    [
                        ("ООО «СибТехСнаб»", "+7 (391) 210-11-22"),
                        ("АО «КрасноярскОпт»", "+7 (391) 245-33-44"),
                        ("ООО «ЭлектроКомплект»", "+7 (391) 278-55-66"),
                        ("ИП Соколов А.В.", "+7 (902) 912-77-88"),
                        ("ООО «ПромСкладСервис»", "+7 (391) 290-99-00"),
                    ],
                )

            # Наполнение справочника складских зон (5 записей)
            cur.execute("SELECT COUNT(*) FROM storage_zones;")
            if cur.fetchone()[0] == 0:
                cur.executemany(
                    "INSERT INTO storage_zones (zone_name, rack_number) VALUES (?, ?);",
                    [
                        ("Зона А (Электроника)", "Стеллаж А-01"),
                        ("Зона Б (Комплектующие)", "Стеллаж Б-04"),
                        ("Зона В (Расходники)", "Стеллаж В-12"),
                        ("Зона Г (Крупногабарит)", "Секция Г-02"),
                        ("Зона Д (Архив и резерв)", "Стеллаж Д-07"),
                    ],
                )

            # Наполнение номенклатуры товаров (5 записей)
            cur.execute("SELECT COUNT(*) FROM products;")
            if cur.fetchone()[0] == 0:
                cur.executemany(
                    """INSERT INTO products (article, title, supplier_id, zone_id, price, quantity)
                       VALUES (?, ?, ?, ?, ?, ?);""",
                    [
                        ("ART-1001", "Коммутатор гигабитный 24 порта", 1, 1, 18500.0, 12),
                        ("ART-1002", "Кабель витая пара UTP Cat.5e (305м)", 3, 3, 6400.0, 25),
                        ("ART-1003", "Источник бесперебойного питания 1500VA", 2, 4, 14200.0, 8),
                        ("ART-1004", "Накопитель SSD NVMe 1TB", 4, 2, 7900.0, 30),
                        ("ART-1005", "Термопаста и набор инструментов", 5, 5, 1350.0, 45),
                    ],
                )
            conn.commit()

    def fetch_all_products(self) -> List[Dict[str, Any]]:
        """Выборка товаров с объединением поставщиков и складских зон (JOIN)"""
        query = """
            SELECT p.id, p.article, p.title, s.supplier_name, z.zone_name,
                   p.price, p.quantity
            FROM products p
            JOIN suppliers s ON p.supplier_id = s.id
            JOIN storage_zones z ON p.zone_id = z.id
            ORDER BY p.id ASC;
        """
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute(query)
            return [dict(row) for row in cur.fetchall()]
