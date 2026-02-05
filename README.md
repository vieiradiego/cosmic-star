# Flask API - Google Antigravity

API básica em Flask transformada do Hello World original.

## 🚀 Instalação

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Execute a aplicação:
```bash
python app.py
```

A API estará disponível em `http://127.0.0.1:5000`

## 📚 Endpoints Disponíveis

### 1. **GET /** - Página Inicial
Retorna mensagem de boas-vindas e lista de endpoints disponíveis.

**Exemplo:**
```bash
curl http://127.0.0.1:5000/
```

**Resposta:**
```json
{
  "message": "Hello World do Google Antigravity",
  "version": "1.0.0",
  "endpoints": {...},
  "execution_time": "0.000123s"
}
```

### 2. **GET /api/greet** - Saudação Personalizada
Retorna uma saudação personalizada.

**Parâmetros:**
- `name` (opcional): Nome da pessoa a ser saudada

**Exemplo:**
```bash
curl "http://127.0.0.1:5000/api/greet?name=Diego"
```

**Resposta:**
```json
{
  "message": "Olá, Diego! Bem-vindo ao Google Antigravity!",
  "name": "Diego",
  "execution_time": "0.000089s"
}
```

### 3. **POST /api/greet** - Criar Saudação
Cria uma saudação personalizada em diferentes idiomas.

**Body (JSON):**
```json
{
  "name": "Diego",
  "language": "en"
}
```

**Idiomas suportados:** `pt`, `en`, `es`, `fr`

**Exemplo:**
```bash
curl -X POST http://127.0.0.1:5000/api/greet \
  -H "Content-Type: application/json" \
  -d '{"name":"Diego","language":"en"}'
```

**Resposta:**
```json
{
  "message": "Hello, Diego!",
  "name": "Diego",
  "language": "en",
  "execution_time": "0.000156s"
}
```

### 4. **GET /api/status** - Status da API
Retorna o status atual da API.

**Exemplo:**
```bash
curl http://127.0.0.1:5000/api/status
```

**Resposta:**
```json
{
  "status": "online",
  "service": "Flask API - Google Antigravity",
  "timestamp": 1738717098.123456,
  "execution_time": "0.000067s"
}
```

## ⚡ Funcionalidades

- ✅ Endpoints RESTful
- ✅ Medição automática de tempo de execução
- ✅ Tratamento de erros (404, 500)
- ✅ Suporte a múltiplos idiomas
- ✅ Respostas em JSON
- ✅ Documentação integrada

## 🛠️ Tecnologias

- Python 3.x
- Flask 3.0.0
- Werkzeug 3.0.1
