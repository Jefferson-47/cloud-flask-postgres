CREATE TABLE usuarios (
id SERIAL PRIMARY KEY,
nome VARCHAR(100),
email VARCHAR(100)
);

INSERT INTO usuarios (nome,email) VALUES
('Ana Silva','ana@email.com'),
('Joao Souza','joao@email.com'),
('Maria Costa','maria@email.com');