import random
import os
import time
import subprocess
import sys

try:
    from PIL import Image
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'Pillow'])

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, 'Images')

words = [f[:-4] for f in os.listdir(IMAGES_DIR) if f.endswith('.png') and not f.endswith('show.png') and os.path.exists(os.path.join(IMAGES_DIR, f[:-4] + 'show.png'))]

def open_image(path):
    if os.name == 'nt':
        return subprocess.Popen(['cmd', '/c', 'start', '', path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
    else:
        return subprocess.Popen(['swappy', '-f', path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def close_viewer():
    if os.name == 'nt':
        subprocess.call(['taskkill', '/f', '/im', 'Microsoft.Photos.exe'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.call(['taskkill', '/f', '/im', 'mspaint.exe'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        subprocess.call(['pkill', 'swappy'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def update_clue(guessed_letter, secret_word, clue):
    for i, letter in enumerate(secret_word):
        if guessed_letter == letter:
            clue[i] = guessed_letter

def play():
    secret_word = random.choice(words)
    clue = ['?' for _ in secret_word]
    heart_symbol = u'\U0001F49A'
    lives = 5
    guessed_word_correctly = False

    open_image(os.path.join(IMAGES_DIR, secret_word + '.png'))

    while lives > 0:
        print(clue)
        print('Lives left: ' + heart_symbol * lives)
        guess = input('Guess the name of the pokemon: ')

        if guess == secret_word:
            guessed_word_correctly = True
            break

        if guess in secret_word:
            update_clue(guess, secret_word, clue)
        else:
            print('Incorrect. You lose a life')
            lives -= 1

    if guessed_word_correctly:
        print('You won! The pokemon was ' + secret_word)
    else:
        print('You lost! The pokemon was ' + secret_word)

    close_viewer()
    open_image(os.path.join(IMAGES_DIR, secret_word + 'show.png'))
    time.sleep(4)
    close_viewer()

while True:
    play()
    again = input('Do you want to continue? (y/n): ').strip().lower()
    if again != 'y':
        print('Thanks for playing!')
        break
