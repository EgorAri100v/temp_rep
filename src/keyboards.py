from vk_api.keyboard import VkKeyboard

def start():
    keyboard = VkKeyboard(one_time=True)
    keyboard.add_button("Задать вопрос", color = 'secondary', payload = None)
    keyboard.add_button("Сотрудничество", color = 'secondary', payload = None)
    return keyboard.get_keyboard()
