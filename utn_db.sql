CREATE DATABASE utn_db;
USE utn_db;

CREATE TABLE usuarios_utn (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(20),
    clave VARCHAR(20),
    apellido VARCHAR(50),
    nombre VARCHAR(50),
    bloqueado CHAR(1)
);

INSERT INTO usuarios_utn (usuario, clave, apellido, nombre, bloqueado) VALUES
('rcsiri','1234','SIRI','Rocio Cecilia','N'),
('mfsilvestre','1234','SILVESTRE','Maria Florencia','N'),
('apessina','1234','PESSINA','Alcides Norman','N'),
('mesposito','1234','ESPOSITO','Marcela Liliana','N');
