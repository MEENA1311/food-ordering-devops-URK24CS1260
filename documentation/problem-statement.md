# FOOD DELIVERY AND MANAGEMENT SYSTEM PROJECT REQUIREMENTS

# 

# 1\.  PROBLEM STATEMENT

# 

# Customers often face difficulties when ordering food through phone calls or separate applications. They may not know which restaurants are

# available, what food items are offered, or the current status of their orders. Restaurants may also find it difficult to manage menus, receive

# orders, coordinate deliveries, and maintain customer details manually.

# 

# The Food Delivery and Management System is developed to provide a single platform where customers can find restaurants, view food menus, place

# orders, make payments, and track deliveries. Restaurants can manage their menus and orders, delivery partners can manage deliveries, and

# administrators can manage the complete system.

# 

# 2\.  USER ROLES AND DESCRIPTIONS

# 

# 2.1 Customer Description: The customer is the person who uses the application to search for restaurants, order food, make payments, and

# receive deliveries.

# 

# Features: - Register and log in. - Manage personal profile. - Search and view restaurants. - Browse food menus and prices. - Add food items to

# the cart. - Place and cancel orders, subject to order status. - Select delivery address. - Make payments. - Track order status. - View previous

# orders. - Give ratings and reviews.

# 

# 2.2 Restaurant Owner / Manager Description: The restaurant owner or manager manages the restaurant profile, food menu, prices, and customer

# orders.

# 

# Features: - Register and manage restaurant details. - Add, edit, and delete food items. - Manage food categories and prices. - Update food

# availability. - View incoming orders. - Accept or reject orders. -Update food preparation status. - Mark orders as ready for pickup. -View order history and sales details.

# 

# 2.3 Delivery Partner Description: The delivery partner collects prepared food from the restaurant and delivers it to the customer.

# 

# Features: - Log in to the system. - View assigned deliveries. - Accept delivery assignments. - View restaurant and customer addresses. - Update

# delivery status. - Mark food as picked up. - Mark orders as delivered. -View completed deliveries.

# 

# 2.4 Administrator Description: The administrator controls and manages the complete food delivery system.

# 

# Features: - Manage customer accounts. - Manage restaurant accounts. - Approve or reject restaurant registrations. - Manage delivery partner

# accounts. - View and manage all orders. - Monitor payments. - Manage offers and coupons. - Handle complaints. - View system reports. - Manage

# system settings.

# 

# 3\.  MAIN SYSTEM MODULES AND THEIR DESCRIPTIONS

# 

# 3.1 User Management Description: This module manages the accounts of customers, restaurant owners, delivery partners, and administrators.

# 

# Features: - User registration and login. - Password management. - Profile update. - Role-based access. - Account activation and

# deactivation.

# 

# 3.2 Restaurant Listing Description: This module displays the restaurants available on the platform so customers can select a restaurant.

# 

# Features: - Display restaurant name, image, address, and cuisine. -Search restaurants. - Filter restaurants by cuisine or rating. - Display

# opening and closing status. - Display restaurant ratings and estimated delivery time.

# 

# 3.3 Menu Management Description: This module allows restaurants to manage the food items available for customers.

# 

# Features: - Add food items. - Update food item details. - Delete food items. - Add food images and descriptions. - Set food prices. - Manage

# food categories. - Update item availability.

# 

# 3.4 Cart Management Description: The cart stores the food items selected by the customer before placing an order.

# 

# Features: - Add items to cart. - Increase or decrease quantity. - Remove items. - View selected items. - Calculate item subtotal. - Display the

# total amount.

# 

# 3.5 Order Management Description: This module manages the complete order process from placing an order to completing delivery.

# 

# Features: - Place orders. - Generate order ID. - Send orders to restaurants. - Allow restaurants to accept or reject orders. - Update

# order preparation status. - View current and previous orders. - Cancel orders according to the cancellation rules.

# 

# 3.6 Payment Management Description: This module handles payments made by customers for their food orders.

# 

# Features: - Display the total payable amount. - Support online payment. - Support cash on delivery if enabled. - Store payment

# transaction details. - Display payment success or failure. - Maintain payment history. - Manage refunds when applicable.

# 

# 3.7 Order Tracking Description: This module allows customers to know the current status of their orders.

# 

# Features: - Display order status. - Show whether the restaurant accepted the order. - Show food preparation status. - Show when the order is

# ready for pickup. - Show when the order is out for delivery. - Show delivery completion status.

# 

# 3.8 Delivery Management Description: This module manages delivery partners and the delivery of orders to customers.

# 

# Features: - Manage delivery partner details. - Assign orders to delivery partners. - Display pickup and delivery addresses. - Update delivery

# status. - Record completed deliveries. - Handle failed deliveries.

# 

# 3.9 Ratings and Reviews Description: This module allows customers to share feedback about restaurants and their food.

# 

# Features: - Give ratings to restaurants. - Write reviews. - View customer reviews. - Calculate average restaurant ratings.

# 

# 3.10 Offers and Coupons Description: This module manages discounts and promotional offers provided to customers.

# 

# Features: - Create coupon codes. - Set discount values. - Set coupon expiry dates. - Apply coupons during checkout. - Validate coupon

# availability.

# 

# 3.11 Notification Management Description: This module sends updates to users about important activities.

# 

# Features: - Registration confirmation. - Order confirmation. - Payment confirmation. - Order status updates. - Delivery updates. - Cancellation

# notifications.

# 

# 3.12 Reports and Dashboard Description: This module provides information about system activities to administrators and restaurant managers.

# 

# Features: - Total number of customers. - Total number of restaurants. -Total orders. - Completed and cancelled orders. - Sales details. -

# Payment details. - Restaurant performance.

# 

# 4\.  TECHNOLOGY REQUIREMENTS

# 

# 4.1 Frontend

# 

# Recommended technology: React.js, HTML, CSS, and JavaScript.

# 

# Description: The frontend is the part of the application that users see and interact with. It provides different screens based on the user’s

# role.

# 

# Frontend responsibilities: - Display registration and login pages. -Display the customer home page. - Display restaurant listings and food

# menus. - Provide cart and checkout pages. - Display payment details. -Display order tracking information. - Provide restaurant management

# pages. - Provide delivery partner pages. - Provide administrator dashboard. - Connect to the backend through APIs. - Support desktop and

# mobile screens.

# 

# Main frontend pages: - Login and Registration - Customer Home Page -Restaurant Listing - Restaurant Details and Menu - Cart - Checkout and

# Payment - My Orders - Order Tracking - Restaurant Dashboard - Menu Management - Delivery Dashboard - Admin Dashboard

# 

# 4.2 Backend

# 

# Recommended technology: Node.js with Express.js.

# 

# Description: The backend handles the application logic and connects the frontend with the database. It processes requests and ensures that users

# can access only the functions allowed for their roles.

# 

# Backend responsibilities: - Register and authenticate users. - Manage user roles and permissions. - Retrieve restaurant details. - Manage

# menus and food items. - Add, update, and remove cart items. - Calculate order totals. - Create and manage orders. - Process payment requests and

# verify payment results. - Assign delivery partners. - Update order and delivery status. - Manage ratings, reviews, and coupons. - Send

# notifications. - Generate reports for administrators.

# 

# The backend provides REST APIs so that the frontend can communicate with the server.

# 

# 4.3 Database

# 

# Recommended technology: MySQL or PostgreSQL.

# 

# Description: The database stores all information required by the food delivery system. It maintains user details, restaurant information,

# menus, orders, payments, and delivery records.

# 

# Main database tables:

# 

# 1\.  Users Stores user ID, name, email, phone number, password, and role.

# 

# 2\.  Restaurants Stores restaurant ID, owner ID, restaurant name,address, contact number, description, and status.

# 

# 3\.  Menu\_Categories Stores category ID, restaurant ID, and category name.

# 

# 4\.  Food\_Items Stores food item ID, restaurant ID, category ID, item name, description, price, image, and availability.

# 

# 5\.  Addresses Stores address ID, customer ID, delivery address, city, postal code, and contact details.

# 

# 6\.  Cart Stores cart ID, customer ID, and restaurant ID.

# 

# 7\.  Cart\_Items Stores cart item ID, cart ID, food item ID, quantity, and price.

# 

# 8\.  Orders Stores order ID, customer ID, restaurant ID, delivery address, order date, total amount, and order status.

# 

# 9\.  Order\_Items Stores order item ID, order ID, food item name,quantity, and price.

# 

# 10\. Payments Stores payment ID, order ID, payment method, transaction ID, amount, and payment status.

# 

# 11\. Delivery\_Partners Stores delivery partner ID, user ID, phone number,and availability status.

# 

# 12\. Deliveries Stores delivery ID, order ID, delivery partner ID, pickup status, delivery status, and delivery date.

# 

# 13\. Reviews Stores review ID, customer ID, restaurant ID, rating, and review description.

# 

# 14\. Coupons Stores coupon ID, coupon code, discount amount, and expiry date.

# 

# 15\. Notifications Stores notification ID, user ID, message, notification type, and date.

# 

# 16\. BASIC SYSTEM WORKFLOW

# 

# 17\. The customer registers and logs in.

# 

# 18\. The customer views available restaurants.

# 

# 19\. The customer selects a restaurant and browses its menu.

# 

# 20\. The customer adds food items to the cart.

# 

# 21\. The customer confirms the delivery address.

# 

# 22\. The customer makes payment or selects cash on delivery.

# 

# 23\. The restaurant receives and accepts the order.

# 

# 24\. The restaurant prepares the food.

# 

# 25\. A delivery partner is assigned to the order.

# 

# 26\. The delivery partner collects the food.

# 

# 27\. The customer tracks the delivery.

# 

# 28\. The delivery partner delivers the food.

# 

# 29\. The order is marked as completed.

# 

# 30\. The customer can provide a rating and review.

# 

# 31\. SUMMARY

# 

# The Food Delivery and Management System provides a common platform for customers, restaurants, delivery partners, and administrators. It

# simplifies restaurant discovery, food ordering, cart management,payment, order tracking, and delivery operations.

# 

# The proposed system uses React.js for the frontend, Node.js and Express.js for the backend, and MySQL or PostgreSQL for the database.

# The system can be developed initially as a web application and extended later with mobile applications, live GPS tracking, automatic delivery

# assignment, and advanced reports.

# 

# 

# 

# 



