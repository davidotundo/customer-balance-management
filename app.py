from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

customers = {
    'David': 2000,
    'Dennis': 3000,
    'Otundo': 350,
    'Orwaya': 560,
    'Jeff': 690
}

@app.route('/', methods=['GET', 'POST'])
def home():
    
    balance = None
    error = None
    found_name = None
    success = None

    if request.method == 'POST':
        customer_name = request.form.get('customer_name', '').strip()
        new_balance = request.form.get('balance', '').strip()


        if not customer_name or not new_balance:
            error = "Please fill in all registration fields."

        elif customer_name.lower() in [name.lower() for name in customers]:
            error = "Customer already exists!"

        else:
            try:
                amount = float(new_balance)

                if amount < 0:
                    error = "Balance cannot be negative."
                else:
                    customers[customer_name] = amount
                    success = f"{customer_name} registered successfully!"

            except ValueError:
                error = "Please enter a valid balance."

    # Customer search
    search_name = request.args.get('customer_name', '').strip()

    if search_name:
        for name, amount in customers.items():
            if name.lower() == search_name.lower():
                found_name = name
                balance = amount
                break

        if found_name is None:
            error = "Customer not found!"
    return render_template('index.html', balance=balance, found_name=found_name,error=error,success=success)

@app.route('/api/balance', methods=['GET'])
def get_balance():
    customer_name = request.args.get('customer_name', '').strip()
    if customer_name:
        for name, balance in customers.items():
            if name.lower() == customer_name.lower():
                return jsonify({
                    'name': customer_name,
                    'balance': balance
                }), 200

    return jsonify({
        'error': 'Customer not found'
    }), 404


if __name__ == '__main__':
    app.run(debug=True)