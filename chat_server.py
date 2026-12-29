import socket  # стандартный модуль для работы с сетью

PORT = 9091
clients = {}   # словарь участников чата: адрес -> имя


def broadcast(sock, text, sender=None):
    """Отправляет сообщение всем участникам, кроме отправителя."""
    for address in clients:
        if address != sender:
            sock.sendto(text.encode("utf-8"), address)


# SOCK_DGRAM - протокол UDP: без установки соединения, отдельными пакетами
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
    sock.bind(("", PORT))       # слушаем порт на всех интерфейсах
    sock.settimeout(1)          # ждём не дольше 1 с, чтобы Ctrl+C работал в Windows
    print(f"Чат-сервер запущен на порту {PORT}, остановка: Ctrl+C")
    try:
        while True:
            try:
                data, addr = sock.recvfrom(4096)   # пакет и адрес отправителя
            except (socket.timeout, ConnectionResetError):
                # нет сообщений или Windows сообщила, что клиент пропал
                continue
            text = data.decode("utf-8", errors="replace")

            if addr not in clients:          # первое сообщение от адреса это имя
                clients[addr] = text
                message = f"* {text} вошёл в чат"
            elif text == "exit":             # участник выходит: удаляем его
                message = f"* {clients.pop(addr)} вышел из чата"
            else:                            # обычное сообщение
                message = f"{clients[addr]}: {text}"

            print(message)
            broadcast(sock, message, sender=addr)
    except KeyboardInterrupt:                # нажали Ctrl+C
        print("Сервер остановлен")
