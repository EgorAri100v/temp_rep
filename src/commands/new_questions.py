import command_system
import users

def new_questions(from_id):
    users.data[from_id] = 2
    return "Напиши новый вопрос"
    
question_command = command_system.Command()
question_command.keys = ["Добавить вопрос", "добавить вопрос"]
question_command.description = 'Добавить вопрос'
question_command.process = new_questions