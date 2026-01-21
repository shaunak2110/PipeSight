CREATE DATABASE pipesight_db;

CREATE USER 'pipesight_user'@'localhost' IDENTIFIED BY 'Pipe@2525';
GRANT ALL PRIVILEGES ON pipesight_db.* TO 'pipesight_user'@'localhost';
FLUSH PRIVILEGES;


USE pipesight_db;

SELECT *
FROM request_logs r
JOIN users u ON r.user_id = u.id
ORDER BY r.request_time DESC
LIMIT 1000;
