CREATE TABLE IF NOT EXISTS login (
    name VARCHAR(50),
    pwd VARCHAR(50)
);

INSERT INTO login (name, pwd) VALUES ('admin', 'admin');

CREATE TABLE IF NOT EXISTS crime_type (
    id SERIAL PRIMARY KEY,
    offence_name VARCHAR(100),
    ipc_section VARCHAR(50),
    details VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS crime_record (
    id SERIAL PRIMARY KEY,
    offence_type INT,
    c_date VARCHAR(20),
    complaint_by VARCHAR(100),
    address VARCHAR(255),
    phone_no VARCHAR(20),
    status VARCHAR(50),
    update_date VARCHAR(20)
);
