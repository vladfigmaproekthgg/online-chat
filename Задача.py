from customtkinter import *
import socket
import threading

# ===================== CLIENT =====================
def receive_messages():
    while True:
        try:
            msg = client_socket.recv(1024).decode()
            if msg:
                chat.configure(state="normal")
                chat.insert("end", msg + "\n")
                chat.configure(state="disabled")
                chat.yview_moveto(1)
        except:
            break  # тихо виходимо при помилках

def send_message():
    msg = entry.get()
    if msg.strip() != "":
        chat.configure(state="normal")
        chat.insert("end", f"Я: {msg}\n")
        chat.configure(state="disabled")
        chat.yview_moveto(1)
        entry.delete(0, "end")
        try:
            client_socket.send(msg.encode())
        except:
            pass  # нічого не виводимо, просто ігноруємо помилку

def connect_to_server():
    global client_socket
    ip = server_ip_entry.get()
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((ip, 5500))  # порт 5500 як у сервері
        threading.Thread(target=receive_messages, daemon=True).start()
    except:
        pass  # нічого не виводимо при помилці підключення

# ===================== GUI =====================
set_appearance_mode("dark")
set_default_color_theme("dark-blue")

window = CTk()
window.geometry('600x700')
window.title("Чат GUI")

# чат
chat = CTkTextbox(
    window,
    width=560,
    height=500,
    corner_radius=8,
    fg_color="#2e2e2e",
    text_color="white",
    state="disabled"
)
chat.place(x=20, y=20)

# поле введення
entry = CTkEntry(
    window,
    width=420,
    height=40,
    corner_radius=8,
    fg_color="#2e2e2e",
    text_color="white",
    placeholder_text="Введіть текст..."
)
entry.place(x=20, y=540)

# кнопка відправки
btn = CTkButton(
    window,
    text='☛',
    font=("Arial", 30),
    width=100,
    height=40,
    command=send_message
)
btn.place(x=460, y=540)

# поле для введення IP сервера
server_ip_entry = CTkEntry(
    window,
    width=200,
    height=30,
    corner_radius=8,
    fg_color="#2e2e2e",
    text_color="white",
    placeholder_text="IP сервера"
)
server_ip_entry.place(x=20, y=600)

# кнопка підключення клієнта
connect_btn = CTkButton(
    window,
    text="Підключитися",
    width=150,
    height=30,
    command=connect_to_server
)
connect_btn.place(x=240, y=600)

window.mainloop()
