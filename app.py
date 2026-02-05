from flask import Flask, jsonify, request
import time
from functools import wraps

app = Flask(__name__)

# Decorator para medir tempo de execução
def measure_time(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        result = f(*args, **kwargs)
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Adiciona tempo de execução à resposta
        if isinstance(result, tuple):
            response, status_code = result
            response_data = response.get_json()
            response_data['execution_time'] = f"{execution_time:.6f}s"
            return jsonify(response_data), status_code
        else:
            response_data = result.get_json()
            response_data['execution_time'] = f"{execution_time:.6f}s"
            return jsonify(response_data)
    
    return decorated_function

# Rota principal - Hello World
@app.route('/')
@measure_time
def hello_world():
    return jsonify({
        "message": "Hello World do Google Antigravity",
        "version": "1.0.0",
        "endpoints": {
            "/": "Mensagem de boas-vindas",
            "/api/greet": "Saudação personalizada (GET)",
            "/api/greet": "Criar saudação (POST)",
            "/api/status": "Status da API"
        }
    })

# Rota de saudação personalizada (GET)
@app.route('/api/greet', methods=['GET'])
@measure_time
def greet_get():
    name = request.args.get('name', 'Visitante')
    return jsonify({
        "message": f"Olá, {name}! Bem-vindo ao Google Antigravity!",
        "name": name
    })

# Rota de saudação personalizada (POST)
@app.route('/api/greet', methods=['POST'])
@measure_time
def greet_post():
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({
            "error": "Campo 'name' é obrigatório",
            "example": {"name": "Seu Nome"}
        }), 400
    
    name = data['name']
    language = data.get('language', 'pt')
    
    greetings = {
        'pt': f"Olá, {name}!",
        'en': f"Hello, {name}!",
        'es': f"Hola, {name}!",
        'fr': f"Bonjour, {name}!"
    }
    
    greeting = greetings.get(language, greetings['pt'])
    
    return jsonify({
        "message": greeting,
        "name": name,
        "language": language
    }), 201

# Rota de status
@app.route('/api/status')
@measure_time
def status():
    return jsonify({
        "status": "online",
        "service": "Flask API - Google Antigravity",
        "timestamp": time.time()
    })

# Tratamento de erro 404
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "error": "Endpoint não encontrado",
        "message": "Verifique a documentação em /"
    }), 404

# Tratamento de erro 500
@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "error": "Erro interno do servidor",
        "message": str(error)
    }), 500

if __name__ == '__main__':
    print("🚀 Iniciando Flask API - Google Antigravity")
    print("📍 Acesse: http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
