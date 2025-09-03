import requests
from flask import Flask, request, jsonify

app = Flask("name")

API_TOKEN = '<YOUR_API_TOKEN>'
URL = f'https://api.telegram.org/bot{API_TOKEN}'

def send_message(chat_id, text):
    params = {
        'chat_id': chat_id,
        'text': text
    }
    requests.post(f'{URL}/sendMessage', params=params)

@app.route('/webhook', methods=['POST'])
def webhook():
    update = request.get_json()

    if 'message' in update:
        chat_id = update['message']['chat']['id']
        message_text = update['message']['text']

        # 简单的命令处理示例
        if message_text.startswith('/kick'):
            if 'administrator' in update['message']['from']['username']:
                user_id_to_kick = message_text.split(' ')[1]  # 假设格式为 /kick <user_id>
                kick_user(chat_id, user_id_to_kick)
                send_message(chat_id, f'User {user_id_to_kick} has been kicked out.')
            else:
                send_message(chat_id, 'You do not have permission to do that.')

        # 其它命令可以在这里添加
    return jsonify({'status': 'ok'})

def kick_user(chat_id, user_id):
    params = {
        'chat_id': chat_id,
        'user_id': user_id
    }
    requests.post(f'{URL}/kickChatMember', params=params)

if "name" == 'main':
    app.run(port=4000)
