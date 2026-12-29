import socket       # работа с сетью
import threading    # потоки: чтобы одновременно печатать и получать сообщения

host = input("IP сервера [localhost]: ") or "localhost"  # Enter = localhost
server = (host, 9091)                                    # адрес чат-сервера
name = input("Ваше имя: ") or "Аноним"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # UDP-сокет
sock.sendto(name.encode("utf-8"), server)                # представляемся серверу


def receive():
    """Постоянно получает сообщения и печатает их."""
    while True:
        try:
            data, _ = sock.recvfrom(4096)   # адрес отправителя нам не нужен
        except ConnectionResetError:        # Windows: сервер не отвечает
            print("Сервер недоступен")
            continue
        except OSError:                     # сокет закрыт, поток завершается
            break
        print(data.decode("utf-8", errors="replace"))


# daemon=True: поток не мешает программе закрыться
threading.Thread(target=receive, daemon=True).start()
print("Пишите сообщения, exit для выхода")

try:
    while True:
        message = input()                   # читаем строку с клавиатуры
        if message == "exit":
            break
        if message:
            sock.sendto(message.encode("utf-8"), server)
except (KeyboardInterrupt, EOFError):       # выход по Ctrl+C
    pass
finally:
    sock.sendto(b"exit", server)            # сообщаем серверу, что выходим
    sock.close()
