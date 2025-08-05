-- Удаление таблиц, если они существуют (в нужном порядке)
DROP TABLE IF EXISTS exchange_rates;
DROP TABLE IF EXISTS currencies;

-- Создание таблицы валют (currencies)
CREATE TABLE currencies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    full_name TEXT NOT NULL,
    sign TEXT
);

-- Создание таблицы курсов обмена (exchange_rates)
CREATE TABLE exchange_rates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    base_currency_id INTEGER NOT NULL,
    target_currency_id INTEGER NOT NULL,
    rate DECIMAL(12,6) NOT NULL,
    UNIQUE(base_currency_id, target_currency_id),
    FOREIGN KEY (base_currency_id) REFERENCES currencies(id),
    FOREIGN KEY (target_currency_id) REFERENCES currencies(id)
);

-- Заполнение таблицы currencies начальными данными
INSERT INTO currencies (code, full_name, sign) VALUES
('USD', 'United States Dollar', '$'),
('EUR', 'Euro', '€'),
('JPY', 'Japanese Yen', '¥');

-- Заполнение таблицы exchange_rates начальными курсами
INSERT INTO exchange_rates (base_currency_id, target_currency_id, rate) VALUES
(
    (SELECT id FROM currencies WHERE code = 'USD'),
    (SELECT id FROM currencies WHERE code = 'EUR'),
    0.91
),
(
    (SELECT id FROM currencies WHERE code = 'EUR'),
    (SELECT id FROM currencies WHERE code = 'USD'),
    1.10
),
(
    (SELECT id FROM currencies WHERE code = 'USD'),
    (SELECT id FROM currencies WHERE code = 'JPY'),
    109.53
);
