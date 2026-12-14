# Flask Customer Balance Management System

A simple customer management web application built with **Python and Flask**. The application allows users to register customers, assign starting balances, search for customer balances, and retrieve customer information through a REST API.

## Features

- **Customer Registration:** Register new customers with their starting balances.
- **Balance Search:** Search for customers by name and view their account balances.
- **REST API:** Retrieve customer balances in JSON format.
- **Input Validation:** Prevent duplicate customer registration and invalid or negative balances.
- **Case-Insensitive Search:** Search for customers regardless of capitalization.
- **Error Handling:** Provides appropriate error messages when customers are not found or invalid information is submitted.

## Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- Jinja2
- JSON

## Project Structure

```text
customer-balance-management/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── README.md
│
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/davidotundo/customer-balance-management.git
```

### 2. Navigate to the project directory

```bash
cd customer-balance-management
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install flask
```

Alternatively, install dependencies using:

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

### 6. Open the application

Visit the following address in your browser:

http://127.0.0.1:5000/

## API Documentation

The application provides an API endpoint for retrieving customer balances.

### Get Customer Balance

**Endpoint:**

```http
GET /api/balance
```

**Query Parameter:**

| Parameter | Description | Required |
|---|---|---|
| customer_name | Name of the customer | Yes |

**Example Request:**

```http
GET /api/balance?customer_name=David
```

**Successful Response (200 OK):**

```json
{
    "name": "David",
    "balance": 2000
}
```

**Customer Not Found (404):**

```json
{
    "error": "Customer not found"
}
```

**Missing Customer Name (400):**

```json
{
    "error": "Please provide a customer name"
}
```

## Sample Customers

The application comes with five sample customers:

| Customer | Balance (KES) |
|---|---:|
| David | 2,000 |
| Dennis | 3,000 |
| Brian | 350 |
| Otieno | 560 |
| Jeff | 690 |

## Limitations

- Customer records are currently stored in a Python dictionary.
- Data is not permanently saved and will be lost when the application restarts.
- The application does not yet include user authentication or role-based access control.

## Future Improvements

- Integrate an SQLite or MySQL database for permanent data storage.
- Add customer balance update functionality.
- Implement customer deletion.
- Introduce user authentication and authorization.
- Add transaction history.
- Improve the user interface and responsiveness.

## Project Pricing

**Development Fee:**

- USD: **$200**
- Kenyan Shillings: **KES 20,000**

*The quoted amount is the development script fee.*

## Author

**David Otundo**

GitHub: https://github.com/davidotundo

## License

This project is available for learning and demonstration purposes. Contact the author for licensing or commercial use.