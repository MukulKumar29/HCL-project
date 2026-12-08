-- 01_schema.sql : table to store the cleaned Portuguese-subject records.
-- record_no is a technical row label (1..649). It is NOT an original student ID.
DROP VIEW IF EXISTS v_student_performance;
DROP TABLE IF EXISTS students;

CREATE TABLE students (
    record_no   INTEGER PRIMARY KEY,
    school      TEXT    NOT NULL CHECK (school IN ('GP','MS')),
    sex         TEXT    NOT NULL CHECK (sex IN ('F','M')),
    age         INTEGER NOT NULL CHECK (age BETWEEN 15 AND 22),
    address     TEXT    NOT NULL CHECK (address IN ('U','R')),
    famsize     TEXT    NOT NULL CHECK (famsize IN ('LE3','GT3')),
    Pstatus     TEXT    NOT NULL CHECK (Pstatus IN ('T','A')),
    Medu        INTEGER NOT NULL CHECK (Medu BETWEEN 0 AND 4),
    Fedu        INTEGER NOT NULL CHECK (Fedu BETWEEN 0 AND 4),
    Mjob        TEXT    NOT NULL,
    Fjob        TEXT    NOT NULL,
    reason      TEXT    NOT NULL,
    guardian    TEXT    NOT NULL,
    traveltime  INTEGER NOT NULL CHECK (traveltime BETWEEN 1 AND 4),
    studytime   INTEGER NOT NULL CHECK (studytime BETWEEN 1 AND 4),
    failures    INTEGER NOT NULL CHECK (failures BETWEEN 0 AND 3),
    schoolsup   TEXT    NOT NULL CHECK (schoolsup IN ('yes','no')),
    famsup      TEXT    NOT NULL CHECK (famsup IN ('yes','no')),
    paid        TEXT    NOT NULL CHECK (paid IN ('yes','no')),
    activities  TEXT    NOT NULL CHECK (activities IN ('yes','no')),
    nursery     TEXT    NOT NULL CHECK (nursery IN ('yes','no')),
    higher      TEXT    NOT NULL CHECK (higher IN ('yes','no')),
    internet    TEXT    NOT NULL CHECK (internet IN ('yes','no')),
    romantic    TEXT    NOT NULL CHECK (romantic IN ('yes','no')),
    famrel      INTEGER NOT NULL CHECK (famrel BETWEEN 1 AND 5),
    freetime    INTEGER NOT NULL CHECK (freetime BETWEEN 1 AND 5),
    goout       INTEGER NOT NULL CHECK (goout BETWEEN 1 AND 5),
    Dalc        INTEGER NOT NULL CHECK (Dalc BETWEEN 1 AND 5),
    Walc        INTEGER NOT NULL CHECK (Walc BETWEEN 1 AND 5),
    health      INTEGER NOT NULL CHECK (health BETWEEN 1 AND 5),
    absences    INTEGER NOT NULL CHECK (absences >= 0),
    G1          INTEGER NOT NULL CHECK (G1 BETWEEN 0 AND 20),
    G2          INTEGER NOT NULL CHECK (G2 BETWEEN 0 AND 20),
    G3          INTEGER NOT NULL CHECK (G3 BETWEEN 0 AND 20)
);
