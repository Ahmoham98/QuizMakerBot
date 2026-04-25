# CRUD & BUSINESS LOGIC

import psycopg2
from schema import bot_db

# CONNECT TO DB, RETURNS: SQLITE3 CONNECTION & CURSOR
def connect_to_db():
    connection = psycopg2.connect(bot_db)
    cursor = connection.cursor()

    return connection, cursor

# INSERT NEW QUESTION
def add_questions(question, option1, option2, option3, option4, correct_option)
    connection, cursor  = connect_to_db()
    cursor.execute(
        '''
        INSERT INTO questions (question, option1, option2, option3, option4, correct_option) VALUES (%s,%s,%s,%s,%s,%s)
        ''', (question, option1, option2, option3, option4, correct_option)
    )
    connection.commit()
    connection.close()

# GET ALL OPTIONS
def get_all_questions():
    connection, cursor = connect_to_db()
    cursor.execute("SELECT * FROM questions")
    questions = cursor.fetchall()
    connection.close()
    return question

# SAVE USER RESULT
def save_user_result(user_id, score):
    connection, cursor = connect_to_db()
    cursor.execute('INSERT INTO results (user_id, score) VALUES (%s,%s)', (user_id, score))
    connection.commit()
    connection.close()
    
# GET USER RESULT
def get_user_results(user_id):
    connection, cursor = connect_to_db()
    cursor.execute('SELECT * FROM results WHERE user_id = %s', (user_id,))
    scores = cursor.fetchall()
    connection.close()