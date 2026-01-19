from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    profit = None
    if request.method == 'POST':
        pack_price = float(request.form.get('pack_price'))
        items_count = int(request.form.get('items_count'))
        
        total_revenue = 0
        
        for i in range(1, items_count + 1):
            price = float(request.form.get(f'price_{i}'))
            amount = float(request.form.get(f'amount_{i}'))
            

            total_revenue += price / amount
            
        profit = total_revenue - pack_price

    return render_template('index.html', profit=profit)

if __name__ == '__main__':
    app.run(debug=True)