import flet as ft 
from datetime import datetime

def main(page: ft.Page):
    page.title = 'Мое первое приложение'
    greeting_text = ft.Text("Hello world")
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_history = []
    history_text = ft.Text('История приветствий:')



    def on_button_click(_):
        name = name_input.value.strip()
        
        # Получаем текущие время и час
        now = datetime.now() 
        timestamp = now.strftime("%H:%M")
        current_hour = now.hour 

        if name:
            
            if 6 <= current_hour < 12:
                greeting_text.value = f"Доброе утро, {name}!"
            elif 12 <= current_hour < 18:
                greeting_text.value = f"Добрый день, {name}!"
            elif 18 <= current_hour <= 23:
                greeting_text.value = f"Добрый вечер, {name}!"
            else: # оставшееся время: с 00:00 до 05:59
                greeting_text.value = f"Доброй ночи, {name}!" 
            
            name_input.value = ''
            history_entry = f"{timestamp} - {greeting_text.value}" 
            greeting_history.append(history_entry)
            history_text.value = "История приветствий: \n" + "\n".join(greeting_history)

        else:
            greeting_text.value = "Введите корректное имя"
            greeting_text.color = ft.Colors.RED
            
        page.update()

    name_input = ft.TextField(label='Введите имя', on_submit=on_button_click)
    name_button = ft.ElevatedButton('send', icon=ft.Icons.SEND, on_click=on_button_click)

    def clear_history(_):
        print(greeting_history)
        greeting_history.clear()
        print(greeting_history)
        history_text.value = 'История приветствий:'
        page.update()


    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    def theme_mode(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else: 
            page.theme_mode = ft.ThemeMode.LIGHT
            
        page.update()

    theme_mode_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=theme_mode)

    page.add(greeting_text, name_input, name_button, clear_button, theme_mode_button, history_text)


ft.app(target=main)