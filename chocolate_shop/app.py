from flask import Flask, render_template

app = Flask(__name__)

products = [
    {
        "name": "Dark Chocolate Delight",
        "description": "Rich and decadent 70% cacao dark chocolate.",
        "price": 5.99
    },
    {
        "name": "Milk Chocolate Classic",
        "description": "Smooth, creamy, and timeless milk chocolate.",
        "price": 4.99
    },
    {
        "name": "White Chocolate Dream",
        "description": "A sweet and velvety white chocolate bar.",
        "price": 6.49
    }
]

@app.route('/')
def index():
    return render_template('index.html', products=products)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
