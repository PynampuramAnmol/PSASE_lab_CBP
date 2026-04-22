CREATE DATABASE campusqr;
USE campusqr;

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password_hash VARCHAR(255),
    role VARCHAR(20)
);

CREATE TABLE events (
    event_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    date DATE,
    venue VARCHAR(100)
);

CREATE TABLE seats (
    seat_id INT AUTO_INCREMENT PRIMARY KEY,
    event_id INT,
    status VARCHAR(20),
    FOREIGN KEY (event_id) REFERENCES events(event_id)
);

CREATE TABLE tickets (
    ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    seat_id INT,
    qr_data TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (seat_id) REFERENCES seats(seat_id)
);

CREATE TABLE attendance (
    ticket_id INT,
    scan_time DATETIME,
    status VARCHAR(20),
    FOREIGN KEY (ticket_id) REFERENCES tickets(ticket_id)
);

INSERT INTO events (title, date, venue) VALUES
('Tech Fest', '2026-03-10', 'Main Auditorium'),
('Cultural Night', '2026-03-15', 'Open Ground');

INSERT INTO seats (event_id, status) VALUES
(1, 'Available'),
(1, 'Available'),
(1, 'Available'),
(2, 'Available'),
(2, 'Available');

