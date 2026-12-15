TASTYGO FOOD ORDERING SYSTEM - PHP + MYSQL MONOLITHIC PROJECT

SETUP (XAMPP / WINDOWS)
1. Extract this folder into C:\xampp\htdocs\
2. Start Apache and MySQL in XAMPP.
3. Open http://localhost/phpmyadmin and import database.sql.
4. Open http://localhost/tastygo_food_ordering/
5. Default MySQL connection is root with blank password. Edit config.php if yours differs.

ADMIN SETUP
1. Register an account on the website.
2. In phpMyAdmin > food_ordering > users, change that user's role to admin.
3. Log out and log in again. The Admin link will appear.

INCLUDED
1. User registration/login
2. Restaurant listing and search
3. Food menus
4. Add/update/remove cart quantities (set quantity to zero to remove)
5. Checkout, delivery address and generated order number
6. COD plus demo UPI/Card selection
7. Customer order tracking
8. Admin order/delivery status updates

IMPORTANT LIMITATIONS
UPI/Card are demo-only. This project does not collect real payments or connect to a payment gateway.
Delivery management is implemented as admin status updates. It does not include driver accounts, assignment, GPS or live maps.
For production, add CSRF protection, HTTPS, payment gateway verification, stronger validation and audit logging.
