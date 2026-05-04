-- Scripts de base de datos para la aplicación Refugio de Animales

-- DDL

-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS animal_shelter;
USE animal_shelter;

-- Crear la tabla de animales
CREATE TABLE IF NOT EXISTS animals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    species VARCHAR(30) NOT NULL,
    age INT NOT NULL,
    is_adopted BOOLEAN
);


-- DML

-- Insertar algunos registros
INSERT INTO animals (name, species, age, is_adopted) VALUES
    ('Alvin', 'Perro', 3, FALSE),
    ('Dexter', 'Gato', 2, FALSE),
    ('Coco', 'Conejo', 1, FALSE),
    ('Rocky', 'Perro', 5, TRUE),
    ('Nala', 'Gato', 4, FALSE)
;