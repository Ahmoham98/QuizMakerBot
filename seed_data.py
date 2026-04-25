# GENERATES SEED DATA FOR THIS PROJECT

import psycopg2
from schema import bot_db

connection = psycopg2.connect(bot_db)
cursor = connection.cursor()


cursor.execute(
    '''
    INSERT INTO questions (question, option1, option2, option3, option4, correct_option) 
    VALUES
    ('پایتون چیست؟', 'یک زبان برنامه نویسی', 'یک حیوان', 'یک سیستم عامل', 'یک مرورگر', '1'),
    ('کدام گزینه نوعی داده در پایتون است؟', 'Car', 'int', 'House', 'Table', '2'),
    ('برای چاپ در پایتون از کدام تابع استفاده می شود؟', 'write()', 'echo()', 'print()', 'out()', '3'),
    ('از کدام دستور در پایتون برای تعریف تابع استفاده می شود؟', 'function', 'def', 'fun', 'define', '2'),
    ('عمگر توان در پایتون کدامیک از موارد زیر است؟', '*', '%', '//', '*', '4')
    
    '''
)

connection.commit()
connection.close()


print('Sample data inserted successfully!')
