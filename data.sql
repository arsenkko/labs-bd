CREATE DATABASE IF NOT EXISTS my_project CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE my_project;

DROP TABLE IF EXISTS user_cities;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS cities;

CREATE TABLE cities (
    id   INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL UNIQUE
);

CREATE TABLE users (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email     VARCHAR(150) NOT NULL UNIQUE,
    city_id   INT NOT NULL,
    CONSTRAINT fk_users_city FOREIGN KEY (city_id) REFERENCES cities(id)
);

CREATE TABLE user_cities (
    user_id INT NOT NULL,
    city_id INT NOT NULL,
    PRIMARY KEY (user_id, city_id),
    CONSTRAINT fk_uc_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    CONSTRAINT fk_uc_city FOREIGN KEY (city_id) REFERENCES cities(id) ON DELETE CASCADE
);

INSERT INTO cities (name) VALUES
('Prague'), ('Lviv'), ('Kyiv');

INSERT INTO users (full_name, email, city_id) VALUES
('Alice Novak', 'alice@example.com', 1),
('Bob Kral', 'bob@example.com', 2),
('Oleh Ploshchinets', 'oleh@example.com', 2);

INSERT INTO user_cities (user_id, city_id) VALUES
(1, 1),
(1, 2),
(2, 2),
(3, 1),
(3, 3);
