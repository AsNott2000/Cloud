from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    # Bu kod çalıştığında ekrana hem mesajı hem de çalıştığı makinenin adını basar.
    return f"Merhaba! Ben Python. Şu an bu konteynerin içindeyim: {os.uname()[1]}"

if __name__ == "__main__":
    # Uygulamayı çalıştır (0.0.0.0 dışarıdan erişime izin ver demektir)
    app.run(host='0.0.0.0', port=5000)


