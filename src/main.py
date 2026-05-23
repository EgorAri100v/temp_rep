from flask import Flask, request
import vk_api
from vk_api.utils import get_random_id
from command_system import command_list
import keyboards
import settings
import users
import question
import csv
app = Flask(__name__)
vk_session = vk_api.VkApi(token=settings.vk_token)
vk = vk_session.get_api()

confirmation_code = 'smthing code'

print(command_list)

@app.route('/my_bot', methods=['POST'])
def bot():
    answer = 'Прости, не понимаю тебя'
    data = request.get_json(force=True, silent=True)
    from_id = data['object']['message']['from_id']
    user_message = data['object']['message']['text'].lower()
###------------------------------------------------------
    if data['object']['message']['reply_message'] and (from_id in settings.admins):
        # Запись нового вопроса
        with open('questions.csv', mode='a', newline="", encoding='utf-8') as file:
            writer = csv.writer(file, delimiter=',', quoting=csv.QUOTE_ALL)
            writer.writerow((data['object']['message']['reply_message']['text'][24:], user_message))
            
        # Отправка нового ответа и удаление вопроса из csv
        rows = []
        with open('senders.csv', mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if(row['Вопрос'] == data['object']['message']['reply_message']['text'][24:]):
                    sender_id = row['id']
            rows = list(reader)
            vk.messages.send(
                message=f"На вопрос {data['object']['message']['reply_message']['text'][24:]} добавлен ответ:\n{user_message}",
                random_id=get_random_id(),
                keyboard=keyboards.start(),
                peer_id=sender_id
            )
        updated_rows = [row for row in rows if row['Вопрос'] != data['object']['message']['reply_message']['text'][24:]]
        with open('senders.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, ['id', 'Вопрос'])
            writer.writeheader()
            writer.writerows(updated_rows)
        return 'ok'
###------------------------------------------------------    
    if not data or 'type' not in data:
        return 'not ok'
    
    if data['type'] == 'confirmation':
        return confirmation_code
    
    elif data['type'] == 'message_new':
        
        

        if not (from_id in users.data):
            users.data[from_id] = 0

        if users.data[from_id] == 1:
            answer = question.get_answer(user_message)
            users.data[from_id] = 0
###------------------------------------------------------
        if users.data[from_id] == 2:
            # Отправка админу
            for admin in settings.admins:
                vk.messages.send(
                    message="Появился новый вопрос: \n" + user_message,
                    random_id=get_random_id(),
                    keyboard=keyboards.start(),
                    peer_id=admin
                )
            # Сохранение отправителя
            with open('senders.csv', mode='a', newline="", encoding='utf-8') as file:
                writer = csv.writer(file,delimeter=',', quoting=csv.QUOTE_ALL)
                writer.writerow((data['object']['message']['peer_id'], user_message))
            users.data[from_id] = 0
            
###------------------------------------------------------
        for c in command_list:
            if user_message in c.keys:
                answer = c.process(from_id)

        vk.messages.send(
            message=answer,
            random_id=get_random_id(),
            keyboard=keyboards.start(),
            peer_id=from_id
        )
        return 'ok'
    return 'ok'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
