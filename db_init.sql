CREATE DATABASE IF NOT EXISTS moodapp_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE moodapp_db;
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  role ENUM('admin','user') DEFAULT 'user',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS moods (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) UNIQUE NOT NULL,
  description VARCHAR(255),
  theme_color VARCHAR(7) DEFAULT '#ffffff'
);
CREATE TABLE IF NOT EXISTS songs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  mood_id INT NOT NULL,
  title VARCHAR(255) NOT NULL,
  artist VARCHAR(255),
  url VARCHAR(500),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (mood_id) REFERENCES moods(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS quotes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  mood_id INT NOT NULL,
  quote TEXT NOT NULL,
  author VARCHAR(255),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (mood_id) REFERENCES moods(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS logs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_text TEXT,
  detected_mood VARCHAR(50),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
INSERT IGNORE INTO moods (id, name, description, theme_color) VALUES
(1, 'happy', 'Bright & energetic', '#FFD54F'),
(2, 'sad', 'Calm & blue', '#4FC3F7'),
(3, 'angry', 'Intense & red', '#EF5350'),
(4, 'relaxed', 'Soft & green', '#81C784'),
(5, 'romantic', 'Soft pink', '#F48FB1');
INSERT IGNORE INTO songs (mood_id, title, artist, url) VALUES
(1, 'Happy Song', 'Artist A', 'https://example.com/song-happy'),
(2, 'Blue Days', 'Artist B', 'https://example.com/song-sad'),
(3, 'Fire Up', 'Artist C', 'https://example.com/song-angry'),
(4, 'Calm Waves', 'Artist D', 'https://example.com/song-relaxed'),
(5, 'Love Melody', 'Artist E', 'https://example.com/song-romantic');
INSERT IGNORE INTO quotes (mood_id, quote, author) VALUES
(1, 'Happiness is an inside job.', 'Author 1'),
(2, 'Tough times never last.', 'Author 2'),
(3, 'Anger is one letter short of danger.', 'Author 3'),
(4, 'Relax and breathe.', 'Author 4'),
(5, 'Love is composed of a single soul.', 'Author 5');
INSERT IGNORE INTO users (username, password, role) VALUES
('admin','admin123','admin');
