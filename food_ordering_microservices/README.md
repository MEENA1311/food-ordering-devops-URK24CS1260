# Food Ordering System — Microservices (No Docker)

This version runs each Flask service directly with Python. Docker and Docker Compose are not required.

## Requirements
- Python 3.10 or newer
- VS Code (recommended)
- Internet connection only to install Python packages

## Project services
- Gateway + web UI: http://127.0.0.1:8000
- User Service: http://127.0.0.1:5001
- Restaurant/Menu Service: http://127.0.0.1:5002
- Order Service: http://127.0.0.1:5003
- Payment Service: http://127.0.0.1:5004
- Delivery Service: http://127.0.0.1:5005

Each service uses its own SQLite database in its own `data` folder. The folders are created automatically.

## Windows setup (recommended)
1. Extract this ZIP.
2. Open the extracted `food_ordering_microservices_no_docker` folder in VS Code.
3. Open Terminal > New Terminal in VS Code.
4. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

5. Install dependencies:

   ```powershell
   pip install -r gateway/requirements.txt
   pip install -r services/user/requirements.txt
   pip install -r services/catalog/requirements.txt
   pip install -r services/order/requirements.txt
   pip install -r services/payment/requirements.txt
   pip install -r services/delivery/requirements.txt
   ```

6. Run `run_windows.bat` by double-clicking it, or from Command Prompt:

   ```powershell
   .\run_windows.bat
   ```

7. Open http://127.0.0.1:8000 in your browser.

The batch file opens one terminal window per service. Keep all six windows open while using the application.

## Run manually (all operating systems)
Open six separate terminals. In each terminal, activate the same virtual environment, then run:

```bash
# Terminal 1
cd services/user
python app.py

# Terminal 2
cd services/catalog
python app.py

# Terminal 3
cd services/order
python app.py

# Terminal 4
cd services/payment
python app.py

# Terminal 5
cd services/delivery
python app.py

# Terminal 6
cd gateway
python app.py
```

Start all five backend services before the gateway. Then visit http://127.0.0.1:8000.

## Test
- Register a user.
- Browse restaurants and menus.
- Add menu items to the cart.
- Place an order.
- Check order history and order details.
- Mark the demo payment as paid.
- Update delivery status.

## Important
- Payment is simulated; no real payment provider is connected.
- Delivery status and delivery partner are simulated.
- This is an educational prototype, not a production-ready system.
- Keep all service terminal windows running. If a port is already in use, stop the other program using that port.
- Do not deploy this local-only configuration unchanged to Render. For Render, configure the internal service URLs using Render's private networking and use persistent databases.
