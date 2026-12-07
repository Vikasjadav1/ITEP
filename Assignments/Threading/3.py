# Q3. Execute multiple tasks

# Create three functions:
# - download_file() – prints Downloading file.
# - play_music() – prints Playing music.
# - send_email() – prints Sending email.
# Execute all three functions using separate threads.
from threading import Thread

def download_file():
    print("Downloading file")

def play_music():
    print("playing music")

def sending_email():
    print("sending mail")

t1=Thread(target=download_file)
t2=Thread(target=play_music)
t3=Thread(target=sending_email)


t1.start()
t2.start()
t3.start()