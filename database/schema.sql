
CREATE TABLE IF NOT EXISTS animals (
id INTEGER PRIMARY KEY AUTOINCREMENT, 
species TEXT NOT NULL, 
birth_date TEXT, 
weight REAL CHECK(weight>0)
);

CREATE TABLE IF NOT EXISTS vaccinesapplication (
id INTEGER PRIMARY KEY AUTOINCREMENT,
animal_id INTEGER NOT NULL,
vaccine_name TEXT NOT NULL,
apply_date TEXT NOT NULL,

FOREIGN KEY (animal_id) 
    REFERENCES animals(id)
);

CREATE TABLE IF NOT EXISTS feedingrecord (
id INTEGER PRIMARY KEY AUTOINCREMENT,
animal_id INTEGER NOT NULL,
feeding_type TEXT NOT NULL,
feeding_quantity REAL NOT NULL CHECK(feeding_quantity > 0),
feeding_date TEXT NOT NULL,

FOREIGN KEY (animal_id)
    REFERENCES animals(id)
);

CREATE TABLE IF NOT EXISTS milkproductionrecord (
id INTEGER PRIMARY KEY AUTOINCREMENT,
animal_id INTEGER NOT NULL,
quantity_production REAL NOT NULL CHECK(quantity_production > 0),
production_date TEXT NOT NULL,

FOREIGN KEY (animal_id)
    REFERENCES animals(id)
)