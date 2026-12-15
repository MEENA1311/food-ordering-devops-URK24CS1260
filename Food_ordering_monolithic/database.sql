CREATE DATABASE IF NOT EXISTS food_ordering CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE food_ordering;
CREATE TABLE users(id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(100) NOT NULL,email VARCHAR(150) UNIQUE NOT NULL,phone VARCHAR(30),password VARCHAR(255) NOT NULL,role ENUM('customer','admin') DEFAULT 'customer',created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE restaurants(id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(120),cuisine VARCHAR(120),emoji VARCHAR(20),active TINYINT DEFAULT 1);
CREATE TABLE menu_items(id INT AUTO_INCREMENT PRIMARY KEY,restaurant_id INT,name VARCHAR(120),description TEXT,price DECIMAL(10,2),emoji VARCHAR(20),available TINYINT DEFAULT 1,FOREIGN KEY(restaurant_id) REFERENCES restaurants(id));
CREATE TABLE orders(id INT AUTO_INCREMENT PRIMARY KEY,user_id INT,order_number VARCHAR(30) UNIQUE,total DECIMAL(10,2),address TEXT,payment_method VARCHAR(30),payment_status VARCHAR(30),status ENUM('Received','Preparing','Picked up','Delivered','Cancelled') DEFAULT 'Received',created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,FOREIGN KEY(user_id) REFERENCES users(id));
CREATE TABLE order_items(id INT AUTO_INCREMENT PRIMARY KEY,order_id INT,item_name VARCHAR(120),quantity INT,price DECIMAL(10,2),FOREIGN KEY(order_id) REFERENCES orders(id) ON DELETE CASCADE);
INSERT INTO restaurants(name,cuisine,emoji) VALUES('Spice Route','South Indian','🍛'),('Urban Pizza','Italian','🍕'),('Green Bowl','Healthy food','🥗'),('Burger Barn','American','🍔');
INSERT INTO menu_items(restaurant_id,name,description,price,emoji) VALUES
(1,'Masala Dosa','Crispy dosa with potato masala',90,'🥞'),(1,'Paneer Butter Masala','Paneer in creamy tomato gravy',190,'🍲'),(1,'Veg Biryani','Aromatic rice with vegetables',160,'🍚'),
(2,'Margherita Pizza','Classic cheese and tomato',220,'🍕'),(2,'Farmhouse Pizza','Pizza loaded with vegetables',290,'🍕'),
(3,'Protein Salad','Greens, chickpeas and dressing',180,'🥗'),(3,'Grilled Veg Wrap','Grilled vegetable wrap',140,'🌯'),
(4,'Classic Veg Burger','Veg patty, lettuce and sauce',130,'🍔'),(4,'Cheese Burger','Veg patty with cheese',160,'🍔');
