CREATE TABLE dataset (
    id SERIAL PRIMARY KEY,
    name VARCHAR(64) UNIQUE NOT NULL,
    description VARCHAR(120)
);

CREATE TABLE uploaded_file (
    id SERIAL PRIMARY KEY,
    filename VARCHAR(128) NOT NULL,
    data BYTEA NOT NULL,
    dataset_id INTEGER REFERENCES dataset(id)
);