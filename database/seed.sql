USE ecommerce_ai;

INSERT INTO clientes (nombre, email, ciudad, fecha_registro) VALUES
('Ana López', 'ana@example.com', 'Puebla', '2026-04-02'),
('Carlos Pérez', 'carlos@example.com', 'CDMX', '2026-04-10'),
('María Torres', 'maria@example.com', 'Guadalajara', '2026-03-15'),
('José Ramírez', 'jose@example.com', 'Monterrey', '2026-02-20'),
('Lucía Gómez', 'lucia@example.com', 'Puebla', '2026-01-05'),
('Fernando Ruiz', 'fernando@example.com', 'CDMX', '2025-12-15'),
('Sofía Hernández', 'sofia@example.com', 'Querétaro', '2026-04-25'),
('Diego Morales', 'diego@example.com', 'Puebla', '2026-05-01');

INSERT INTO categorias (nombre) VALUES
('Electrónica'),
('Hogar'),
('Ropa'),
('Deportes');

INSERT INTO productos (nombre, id_categoria, precio, stock_actual, stock_minimo, activo) VALUES
('Laptop Lenovo', 1, 14500.00, 8, 5, TRUE),
('Mouse inalámbrico', 1, 350.00, 3, 10, TRUE),
('Teclado mecánico', 1, 1200.00, 4, 6, TRUE),
('Silla ergonómica', 2, 4300.00, 12, 4, TRUE),
('Escritorio madera', 2, 5200.00, 2, 5, TRUE),
('Playera deportiva', 3, 280.00, 40, 15, TRUE),
('Tenis running', 4, 1800.00, 6, 8, TRUE),
('Balón profesional', 4, 650.00, 20, 10, TRUE);

INSERT INTO pedidos (id_cliente, fecha_pedido, estado, total) VALUES
(1, '2026-05-02 10:15:00', 'pagado', 14850.00),
(2, '2026-05-03 11:20:00', 'pendiente', 6400.00),
(3, '2026-05-04 18:45:00', 'pagado', 3600.00),
(4, '2026-05-05 19:05:00', 'pendiente', 9500.00),
(5, '2026-04-12 09:30:00', 'enviado', 10400.00),
(6, '2026-04-20 20:10:00', 'pagado', 21500.00),
(7, '2026-04-25 13:40:00', 'cancelado', 1800.00),
(8, '2026-05-08 21:25:00', 'pagado', 6800.00),
(1, '2026-03-15 17:30:00', 'pagado', 5200.00),
(2, '2026-02-10 12:00:00', 'enviado', 4300.00),
(3, '2026-01-22 16:10:00', 'pagado', 15000.00);

INSERT INTO detalle_pedido (id_pedido, id_producto, cantidad, precio_unitario, subtotal) VALUES
(1, 1, 1, 14500.00, 14500.00),
(1, 2, 1, 350.00, 350.00),

(2, 5, 1, 5200.00, 5200.00),
(2, 3, 1, 1200.00, 1200.00),

(3, 7, 2, 1800.00, 3600.00),

(4, 4, 1, 4300.00, 4300.00),
(4, 5, 1, 5200.00, 5200.00),

(5, 5, 2, 5200.00, 10400.00),

(6, 1, 1, 14500.00, 14500.00),
(6, 4, 1, 4300.00, 4300.00),
(6, 7, 1, 1800.00, 1800.00),
(6, 8, 1, 650.00, 650.00),
(6, 6, 1, 250.00, 250.00),

(7, 7, 1, 1800.00, 1800.00),

(8, 5, 1, 5200.00, 5200.00),
(8, 8, 1, 650.00, 650.00),
(8, 2, 2, 350.00, 700.00),
(8, 6, 1, 250.00, 250.00),

(9, 5, 1, 5200.00, 5200.00),

(10, 4, 1, 4300.00, 4300.00),

(11, 1, 1, 14500.00, 14500.00),
(11, 2, 1, 350.00, 350.00),
(11, 6, 1, 150.00, 150.00);