-- Practice database for the CodeClass SQL course. Every name and score is invented.
PRAGMA foreign_keys = ON;
CREATE TABLE students (
  id    INTEGER PRIMARY KEY,
  name  TEXT NOT NULL,
  city  TEXT,
  age   INTEGER
);
CREATE TABLE courses (
  id      INTEGER PRIMARY KEY,
  title   TEXT NOT NULL UNIQUE,
  teacher TEXT NOT NULL,
  fee     INTEGER NOT NULL
);
CREATE TABLE enrolments (
  student_id INTEGER NOT NULL REFERENCES students(id),
  course_id  INTEGER NOT NULL REFERENCES courses(id),
  score      INTEGER,
  PRIMARY KEY (student_id, course_id)
);
INSERT INTO students VALUES
  (1, 'Ada', 'Lagos', 17), (2, 'Bayo', 'Abuja', 19), (3, 'Chika', 'Enugu', 18), (4, 'Dayo', 'Lagos', 21),
  (5, 'Efe', 'Ibadan', 17), (6, 'Femi', 'Lagos', 20), (7, 'Grace', NULL, 19), (8, 'Hauwa', 'Abuja', 18);
INSERT INTO courses VALUES
  (1, 'Python', 'Mrs Bello', 15000), (2, 'Web Design', 'Mr Okoro', 12000),
  (3, 'Databases', 'Mrs Bello', 18000), (4, 'Robotics', 'Dr Sani', 30000);
INSERT INTO enrolments VALUES
  (1, 1, 82), (1, 3, 74), (2, 1, 47), (3, 2, 91), (3, 1, 88), (4, 2, 63),
  (5, 1, 55), (5, 2, 70), (6, 3, 39), (7, 3, NULL), (2, 3, 66);
