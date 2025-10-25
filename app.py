from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Bot Flask activo en Render"

@app.route('/webhook', methods=['POST'])
def webhook():
    incoming_msg = request.values.get('Body', '').lower()
    response = ""

    if "hola" in incoming_msg:
        response = "👋 ¡Hola! Bienvenido al asistente Consul. ¿En qué puedo ayudarte hoy?"
    elif "cita" in incoming_msg:
        response = "📅 Para agendar una cita, por favor indícame el día y la hora."
    else:
        response = "🤖 No entendí tu mensaje. Escribe 'hola' para comenzar."

    return response, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
