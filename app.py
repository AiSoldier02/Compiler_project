from flask import Flask, render_template, request, jsonify
from logic_tac import generate_tac
from logic_quadruple import generate_quadruple
from logic_triple import generate_triple
from logic_indirect_triple import generate_indirect_triple # NEW IMPORT
from logic_postfix import generate_postfix
from logic_syntax_tree import generate_syntax_tree

app = Flask(__name__)

# --- Frontend Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/tac')
def tac_page():
    return render_template('tac.html')

@app.route('/quadruple')
def quadruple_page():
    return render_template('quadruple.html')

@app.route('/triple')
def triple_page():
    return render_template('triple.html')

# NEW FRONTEND ROUTE
@app.route('/indirect_triple')
def indirect_triple_page():
    return render_template('indirect_triple.html')

@app.route('/postfix')
def postfix_page():
    return render_template('postfix.html')

@app.route('/syntax_tree')
def syntax_tree_page():
    return render_template('syntax_tree.html')

# --- Backend API Routes ---
@app.route('/api/generate_tac', methods=['POST'])
def api_tac():
    data = request.get_json()
    return jsonify({"result": generate_tac(data.get('expression', ''))})

@app.route('/api/generate_quadruple', methods=['POST'])
def api_quadruple():
    data = request.get_json()
    return jsonify({"result": generate_quadruple(data.get('expression', ''))})

@app.route('/api/generate_triple', methods=['POST'])
def api_triple():
    data = request.get_json()
    return jsonify({"result": generate_triple(data.get('expression', ''))})

# NEW BACKEND API ROUTE
@app.route('/api/generate_indirect_triple', methods=['POST'])
def api_indirect_triple():
    data = request.get_json()
    return jsonify({"result": generate_indirect_triple(data.get('expression', ''))})

@app.route('/api/generate_postfix', methods=['POST'])
def api_postfix():
    data = request.get_json()
    result = generate_postfix(data.get('expression', ''))
    return jsonify({"result": result})

@app.route('/api/generate_syntax_tree', methods=['POST'])
def api_syntax_tree():
    data = request.get_json()
    result = generate_syntax_tree(data.get('expression', ''))
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
