CREATE USER 'utn_user'@'localhost' IDENTIFIED BY '';
GRANT ALL PRIVILEGES ON utn_db.* TO 'utn_user'@'localhost';
FLUSH PRIVILEGES;