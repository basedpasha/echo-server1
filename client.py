import socket  # стандартный модуль для работы с сетью

HOST = "localhost"   # адрес сервера; для другой машины впишите его IP
PORT = 9090          # порт должен совпадать с портом сервера

# создаём TCP-сокет, with закроет его автоматически
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect((HOST, PORT))      # подключаемся к серверу
    print(f"Соединение с сервером {HOST}:{PORT} установлено")

    while True:
        message = input("Введите строку (exit для выхода): ")
        if not message:             # пустую строку не отправляем
            continue
        data = message.encode("utf-8")   # строка -> байты
        sock.sendall(data)               # отправляем все байты
        print("Данные отправлены серверу")
        if message == "exit":            # завершаем работу
            break

        reply = b""                      # сюда собираем ответ
        while len(reply) < len(data):    # ответ может прийти частями
            chunk = sock.recv(1024)
            if not chunk:                # сервер закрыл соединение
                break
            reply += chunk
        if not reply:
            print("Сервер закрыл соединение")
            break
        # байты -> строка
        print("Приняты данные от сервера:", reply.decode("utf-8", errors="replace"))

print("Соединение с сервером разорвано")
