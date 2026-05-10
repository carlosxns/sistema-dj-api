from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
from flask_cors import CORS

app = Flask(__name__)
# Habilita o CORS para permitir que o front-end (HTML) converse com a API
CORS(app)

# Configuração de segurança do JWT
app.config['JWT_SECRET_KEY'] = 'chave-secreta-super-segura-dj'
jwt = JWTManager(app)

# Nosso "Banco de Dados" em memória (Arrays)
users = []
musicas = [
    {"id": 1, "titulo": "Hear Me Now", "artista": "Alok"},
    {"id": 2, "titulo": "Titanium", "artista": "David Guetta"},
    {"id": 3, "titulo": "Wake Me Up", "artista": "Avicii"}
]

# Rota 1: Registro
@app.route('/register', methods=['POST'])
def register():
    dados = request.get_json()
    email = dados.get('email')
    password = dados.get('password')

    # Verifica se o e-mail tem o caractere '@'
    if not email or "@" not in email:
        return jsonify({"msg": "Por favor, insira um e-mail válido!"}), 400

    if not password:
        return jsonify({"msg": "A senha é obrigatória!"}), 400

    users.append({"email": email, "password": password})
    return jsonify({"msg": "Usuário registrado com sucesso!"}), 201

# Rota 2: Login
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    # Procura o usuário no array
    user = next((u for u in users if u['email'] == data['email'] and u['password'] == data['password']), None)

    if user:
        # Se achou, gera o Token
        token = create_access_token(identity=data['email'])
        return jsonify({'token': token}), 200
    
    return 'Credenciais inválidas', 401

# Rota 3: Listar Músicas (Protegida)
@app.route('/musicas', methods=['GET'])
@jwt_required()
def get_musicas():
    # Só chega aqui quem mandou o Token válido no cabeçalho
    return jsonify(musicas), 200

if __name__ == '__main__':
    app.run(debug=True)