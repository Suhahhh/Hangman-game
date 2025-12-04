

import random
from flask import Flask, render_template, request, redirect, url_for, flash
import logging.config

logging.config.fileConfig('config.ini')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = 'hangmansecretkey'  # Needed for flash messages

words = ['python', 'hangman', 'flask', 'beginner', 'code','game','computer','programming','mentor','project','team','task','winner','loser','start','finish']
secret_word = random.choice(words)
guessed_letters = []
lives = 6

def reset_game():
    global secret_word, guessed_letters, lives
    secret_word = random.choice(words)
    guessed_letters = []
    lives = 6
    logging.info(f'New game started. Secret word: {secret_word}. Lives: {lives}. Guessed letters: {guessed_letters}.')

def check_word():
    return ' '.join([letter if letter in guessed_letters else '_' for letter in secret_word])

@app.route('/')
def index():

    """
    Renders the main game page with the current state of the game.

    Returns:
        Rendered HTML template for the index page displaying the secret word
        with guessed letters, remaining lives, and the list of guessed letters.
    """


    display_word = check_word()
    return render_template('index.html', word=display_word, lives=lives, guessed_letters=guessed_letters)

@app.route('/guess', methods=['POST'])
def guess():
    global lives
    letter = request.form['letter'].lower()  # Convert input to lowercase

    # Check if input is a single letter
    if not letter.isalpha() or len(letter) != 1:
        logging.warning(f'Invalid input: {letter}')
        flash('Please enter a valid letter (A-Z).')  # Flash message to alert user
        return redirect(url_for('index'))  # Redirect to the main page with the error

    if letter not in guessed_letters:
        guessed_letters.append(letter)
        logging.info(f'Letter guessed: {letter}. Lives: {lives}. Guessed letters: {guessed_letters}.')
        if letter not in secret_word:
            lives -= 1
            logging.info(f'Letter not in secret word. Lives: {lives}. Guessed letters: {guessed_letters}.')
        else:
            logging.info(f'Letter in secret word. Lives: {lives}. Guessed letters: {guessed_letters}.')
    
    display_word = check_word()
    if '_' not in display_word:
        logging.info(f'Word guessed. Lives: {lives}. Guessed letters: {guessed_letters}.')
        return redirect(url_for('win'))
    elif lives == 0:
        logging.info(f'Game over. Lives: {lives}. Guessed letters: {guessed_letters}.')
        return redirect(url_for('lose'))
    
    return render_template('index.html', word=display_word, lives=lives, guessed_letters=guessed_letters)

@app.route('/win')
def win():
    logging.info(f'Word guessed. Lives: {lives}. Guessed letters: {guessed_letters}.')
    return render_template('win.html', word=secret_word)

@app.route('/lose')
def lose():
    logging.info(f'Game over. Lives: {lives}. Guessed letters: {guessed_letters}.')
    return render_template('lose.html', word=secret_word)

@app.route('/play_again')
def play_again():
    logging.info(f'Play again button clicked. Lives: {lives}. Guessed letters: {guessed_letters}.')
    reset_game()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)