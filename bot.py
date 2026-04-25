# BOT AND BOT RELATED OPERATIONS
from telebot import TeleBot
import query
from dotenv import load_dotenv
import os

# USING FLASK FRAMWORK AND FLASK_REQUEST FOR HANDLING HTTP REQUESTS AND DEPLOYING THE BOT :)
import flask
from flask import request

from schema import create_tables

create_tables()

load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

bot = TeleBot(TOKEN, threaded=False)

app = flask.Flask(__name__)

user_answers = {}

# START COMMAND
@bot.message_handler(commands=['start'])
def send_welcome(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    keyboard.add('Add Question', 'Take Quiz' ,'My Results')
    bot.send_message(message.chat.id, 'Welcome to our quiz maker!\nClick on Exam to start the quiz', reply_markup=keyboard)

# HADNLE MAIN MANU
@bot.send_message(func = lambda msg: msg.text in ['Add Question', 'Take Quiz', 'My Results'])
def menu_handler(message):
    if message.text == 'Add Question':
        bot.send_msesage(message.chat.id, 'send me the question with the following format:\n question | option1 | option2 | option3 | option4 | correct_option_number')
        bot.register_next_step_handler(message, add_question_handler)
    elif message.text == 'Take Quiz':
        start_quiz(message)
    elif message.text == 'My Results':
        scores = query.get_user_results(messsage.from_user.id)
        if scores:
            avg = sum(s[0] for s in scores) / len(scores)
            bot.send_message(message.chat.id, f'Your past scores: {s[0] for s in scores}\nAvarage: {avg:.2f}')
        else:
            bot.send_message(message.chat.id, 'No results found!')

# ADD QUESTION HADNLER FUNCTION
def add_question_handler(message):
    try:
        parts = message.text.split('|')
        if len(parts) != 6:
            raise VAlueError
        question, o1, o2, o3, o4, correct_answer = [p.strip() for p in parts]
        query.add_questions(question, o1, o2, o3, o4, int(correct_answer))
        bot.send_message(message.chat.id, 'Question added successfully!')
    except Exception:
            bot.send_message(message.chat.id, 'Invalid format: Try again!')

# START QUIZ FUNCTION: SHOWS CORRECT QUESTION TO USERS BASE ON USER STATE
def start_quiz(message):
    questions = query.get_all_questions()
    if not questions:
        bot.send_message(message.chat.id, 'No Question available yet...')
        return
    user_answers[message.from_user.id] = {'questions': questions, 'current': 0, 'score': 0}
    send_question(message.chat.id, message.from_user.id)

'''
user_answers ; {
    'user_id': {
        'questions': [questions],    #List of questions you got from db
        'current': 0,
        'score': 0
    },
    'user_id': {
        'questions': [questions],    #List of questions you got from db
        'current': 1,
        'score': 0
    },
    'user_id': {
        'questions': [questions],    #List of questions you got from db
        'current': 3,
        'score': 2
    },
    'user_id': {
        'questions': [questions],    #List of questions you got from db
        'current': 10,
        'score': 6
    }
}

'''

# SEND QUESTION FUNCTION: SENDS QUESTIONS BEAUTIFUED USING CURRENT USER STATE AND WAITS FOR NEXT ANSWER
# GIVE USER OPTIONS AS INLINE KEYBOARD FOR USER TO REPLY
def send_question(chat_id, user_id):
    state = user_answers[user_id]
    if state['current'] < len(state['questions']):
        q = state['questions'][state['current']]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
        markup.add('1', '2', '3', '4')
        bot.send_message(chat_id, f'Question: {q[1]}\n 1) {q[2]}\n2) {q[3]}\n3) {q[4]}\n4) {q[5]}', reply_markup=markup)
        bot.register_next_step_handler_by_chat_id(chat_id, check_answer)
    else:
        finish_quiz(chat_id, user_id)
'''
    Q: question?
    1) option1
    2) option2
    3) option3
    4) option4
'''

# CHECK ANSWER FUNCTION: ON SEND QUESTION FUNCTION RESPONSE, CHECK IF IT'S CORRECT AND INCREASE CURRENT STATE BY ONE
# INCREASE USER SCORE STATE BY ONE IF ANSWER WAS TRUE
# CALLS SEND QUESTION FUNCTION AGAIN AFTER FINISHING FOR USER TO MOVE IN QUESTIONS AND ANSWER OTHER QUESTIONS
def check_answer(message):
    # TODO: CHECK IF USER ENTERS A VALID NUMBER BETWEEN 1 - 4
    user_id = message.from_user.id
    state = user_answers[user_id]
    q = state['questions'][state['current']]
    try:
        if int(message.text) == q[6]
            state['score'] += 1
    except: 
        pass
    state['current'] += 1
    bot.send_question(message.chat.id, user_id)


# FINISH QUIZ FUNCTION: COUNTS USER SCORES AND SAVE USER QUIZ RESULT IN DB
def finish_quiz(chat_id, user_id):
    state = user_answers['user_id']
    score = state['score']
    total = len(state['questions'])
    query.save_user_result(user_id, score)

    # SHOW BOT OPTIONS: USER DON'T NEED TO SEND /START AGAIN
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add('Add Question', 'Take Quiz' ,'My Results')

    bot.send_message(chat_id, f'Quiz finished! your score: {score}/{total}', reply_markup=markup)
    del user_answer[user_id]



@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    raw = request.get_data().decode("utf-8")
    print(f'Raw update: {raw}')    # LOG THE FULL PAYLOAD
    update = types.Update.de_json(raw)
    print(f'Parsed update: {update}')   # LOG THE PARSED UPDATE
    bot.process_new_updates([update])
    return "OK", 200

@app.route("/")
def index():
    return "Bot is running!", 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080)
