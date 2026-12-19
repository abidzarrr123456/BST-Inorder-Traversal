from flask import Flask, render_template, request, jsonify
from bst_algo import run_benchmark

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    payload = request.get_json()
    max_n = int(payload.get('max_n', 5000))
    case_type = payload.get('case_type', 'average')

    step = max(1, max_n // 5)
    sizes = [10, step, step * 2, step * 3, step * 4, max_n]
    sizes = sorted(list(set(s for s in sizes if s <= max_n)))

    benchmark_data, sample_products = run_benchmark(sizes, case_type)
    return jsonify({
        'benchmark': benchmark_data,
        'products': sample_products
    })

if __name__ == '__main__':
    app.run(debug=True)