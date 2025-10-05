-- Create events table for sports-svc
CREATE TABLE IF NOT EXISTS events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(100) NOT NULL,
    date DATETIME NOT NULL,
    location VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create registrations table for sports-svc
CREATE TABLE IF NOT EXISTS registrations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    event_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE,
    UNIQUE KEY unique_registration (student_id, event_id)
);

-- Insert sample events
INSERT INTO events (name, type, date, location) VALUES
('Basketball Tournament', 'sport', '2024-02-15 18:00:00', 'Sports Complex'),
('Soccer Match', 'sport', '2024-02-20 16:00:00', 'Main Field'),
('Tennis Championship', 'sport', '2024-02-25 14:00:00', 'Tennis Courts'),
('Volleyball League', 'sport', '2024-03-01 17:00:00', 'Volleyball Court'),
('Swimming Competition', 'sport', '2024-03-05 15:00:00', 'Swimming Pool'),
('Study Group Meeting', 'academic', '2024-02-18 19:00:00', 'Library Room 101'),
('Career Fair', 'academic', '2024-02-22 10:00:00', 'Main Auditorium'),
('Workshop: Time Management', 'academic', '2024-02-28 16:00:00', 'Conference Room A');

-- Generate additional fake data for events (to reach 20,000+ records requirement)
DELIMITER $$
CREATE PROCEDURE GenerateEvents()
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE event_names TEXT DEFAULT 'Marathon,Cycling Race,Rock Climbing,Badminton,Table Tennis,Chess Tournament,Debate Competition,Art Exhibition,Music Concert,Dance Performance,Coding Competition,Hackathon,Science Fair,Book Club,Photography Workshop';
    DECLARE event_types TEXT DEFAULT 'sport,sport,sport,sport,sport,academic,academic,cultural,cultural,cultural,academic,academic,academic,academic,academic';
    DECLARE locations TEXT DEFAULT 'Stadium,Sports Center,Climbing Wall,Badminton Hall,Recreation Center,Chess Room,Auditorium,Gallery,Concert Hall,Theater,Computer Lab,Innovation Hub,Science Building,Library,Art Studio';
    
    WHILE i <= 1000 DO
        INSERT INTO events (name, type, date, location) VALUES (
            CONCAT(
                SUBSTRING_INDEX(SUBSTRING_INDEX(event_names, ',', 1 + (i % 15)), ',', -1),
                ' #', i
            ),
            SUBSTRING_INDEX(SUBSTRING_INDEX(event_types, ',', 1 + (i % 15)), ',', -1),
            DATE_ADD('2024-01-01', INTERVAL FLOOR(RAND() * 365) DAY) + INTERVAL FLOOR(RAND() * 24) HOUR,
            SUBSTRING_INDEX(SUBSTRING_INDEX(locations, ',', 1 + (i % 15)), ',', -1)
        );
        SET i = i + 1;
    END WHILE;
END$$
DELIMITER ;

-- Generate additional fake data for registrations (to reach 20,000+ records requirement)
DELIMITER $$
CREATE PROCEDURE GenerateRegistrations()
BEGIN
    DECLARE i INT DEFAULT 1;
    DECLARE max_event_id INT;
    DECLARE random_event_id INT;
    DECLARE random_student_id INT;
    
    SELECT MAX(id) INTO max_event_id FROM events;
    
    WHILE i <= 25000 DO
        SET random_event_id = FLOOR(1 + (RAND() * max_event_id));
        SET random_student_id = FLOOR(1 + (RAND() * 5000));
        
        INSERT IGNORE INTO registrations (student_id, event_id) VALUES (
            random_student_id,
            random_event_id
        );
        SET i = i + 1;
    END WHILE;
END$$
DELIMITER ;

-- Call procedures to generate data
CALL GenerateEvents();
CALL GenerateRegistrations();

-- Drop procedures after use
DROP PROCEDURE GenerateEvents;
DROP PROCEDURE GenerateRegistrations;
