import command_system
import users

def question(from_id):
    users.data[from_id] = 1
    return "Напиши свой вопрос"

question_command = command_system.Command()
question_command.keys = ["задать вопрос", "Задать вопрос"]
question_command.description = 'Задать интересующий вопрос'
question_command.process = question