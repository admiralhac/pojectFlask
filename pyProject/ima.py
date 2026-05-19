from flask import Flask, jsonify, request

app = Flask(__name__)

# 🌐 Встроенная веб-страница (HTML + CSS + JS)
HTML_PAGE = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flask Web + API (Single File)</title>
    <style>
        body { font-family: system-ui, sans-serif; margin: 0; padding: 40px 20px; background: #f5f7fa; color: #333; }
        .container { max-width: 700px; margin: 0 auto; background: #fff; padding: 30px; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.08); }
        h1 { margin-top: 0; }
        button { padding: 10px 16px; margin: 5px; background: #0066cc; color: #fff; border: none; border-radius: 6px; cursor: pointer; font-size: 14px; }
        button:hover { background: #0052a3; }
        button.secondary { background: #6c757d; }
        button.secondary:hover { background: #545b62; }
        pre { background: #f8f9fa; padding: 15px; border-radius: 8px; overflow-x: auto; font-size: 13px; line-height: 1.5; min-height: 40px; border: 1px solid #e9ecef; }
        .info { color: #666; font-size: 14px; margin-bottom: 20px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🌐 Flask WebServer + REST API</h1>
        <p class="info">Всё в одном файле. Нажмите кнопки ниже, чтобы протестировать API.</p>
        
        <div>
            <button onclick="fetchHello()">📡 GET /api/hello</button>
            <button class="secondary" onclick="fetchEcho()">📤 POST /api/echo</button>
        </div>

        <h3>📦 Ответ API:</h3>
        <pre id="output">Нажмите кнопку, чтобы сделать запрос...</pre>
    </div>

    <script>
        async function fetchHello() {
            try {
                const res = await fetch('/api/hello');
                document.getElementById('output').textContent = JSON.stringify(await res.json(), null, 2);
            } catch (err) {
                document.getElementById('output').textContent = `❌ Ошибка: ${err.message}`;
            }
        }

        async function fetchEcho() {
            try {
                const res = await fetch('/api/echo', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        message: "Привет с фронтенда!",
                        timestamp: new Date().toISOString()
                    })
                });
                document.getElementById('output').textContent = JSON.stringify(await res.json(), null, 2);
            } catch (err) {
                document.getElementById('output').textContent = `❌ Ошибка: ${err.message}`;
            }
        }
    </script>
</body>
</html>"""

# 🌐 Веб-маршрут: отдаёт встроенную HTML-страницу
@app.route('/')
def index():
    return HTML_PAGE

# 🔌 API: GET-запрос
@app.route('/api/hello', methods=['GET'])
def hello_api():
    return jsonify({
        "message": "Привет из API!",
        "status": "success",
        "timestamp": "2026-05-20T12:00:00Z"
    })

# 🔌 API: POST-запрос с эхом данных
@app.route('/api/echo', methods=['POST'])
def echo_api():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Отправьте JSON в теле запроса"}), 400
    return jsonify({
        "received": data,
        "status": "success"
    })

# 🛑 Универсальная обработка 404
@app.errorhandler(404)
def not_found(e):
    if request.path.startswith('/api/'):
        return jsonify({"error": "Ресурс не найден"}), 404
    return "<h1>404 Not Found</h1><p><a href='/'>На главную</a></p>", 404, {'Content-Type': 'text/html'}

if __name__ == '__main__':
    # debug=True для разработки. В продакшене: debug=False + gunicorn
    app.run(debug=True, host='0.0.0.0', port=5000)