@echo off
echo Install requirements in each service folder before running this script.
start "User Service" cmd /k "cd services\user && python app.py"
start "Catalog Service" cmd /k "cd services\catalog && python app.py"
start "Order Service" cmd /k "cd services\order && python app.py"
start "Payment Service" cmd /k "cd services\payment && python app.py"
start "Delivery Service" cmd /k "cd services\delivery && python app.py"
timeout /t 3 >nul
start "API Gateway" cmd /k "cd gateway && python app.py"
echo Open http://127.0.0.1:8000
