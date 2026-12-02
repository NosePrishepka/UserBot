from pyrogram import Client
from pyrogram.types import InputMediaPhoto
from pyrogram.enums import ChatAction, ParseMode    #"печатает..." и HTML

import asyncio
import sys
import os



api_id = ???                              #Замени на свой https://my.telegram.org/apps
api_hash = '???'   #Замени на свой https://my.telegram.org/apps








quantity_photos = int(input("""
=================================
== введи количество фотографий ==
==        (от 1 до 10)         ==
=================================

↓↓
"""))



print("""
================================
== введи текст для сообщения: ==
==                            ==
== • Для переноса строки      ==
==   нажимай Enter            ==
== • Чтобы оставить пустую    ==
==   строку - просто нажми    ==
==   Enter и продолжай        ==
== • Для завершения ввода     ==
==   нажми Enter ДВАЖДЫ       ==
==   подряд на пустой строке  ==
================================
""")

lines = []
empty_count = 0

while True:
    line = input()
    
    if line == "":
        empty_count += 1
        if empty_count == 2:  # Две пустые строки подряд = завершение
            break
        lines.append(line)  # Добавляем пустую строку
    else:
        empty_count = 0  # Сбрасываем счётчик, если строка не пустая
        lines.append(line)

cap_photo = "\n".join(lines)







# ========= НОВАЯ ЧАСТЬ: ВЫБОР ЧАТОВ =========

print("""
=================================
==     НАСТРОЙКА ЧАТОВ        ==
=================================
""")






# Вводим количество чатов (максимум 25)
while True:
    try:
        chats_count = int(input("""
Введите количество чатов для отправки
(от 1 до 25, максимум 25):

↓↓↓
"""))
        if 1 <= chats_count <= 25:
            break
        else:
            print("❌ Ошибка: введите число от 1 до 25!")
    except ValueError:
        print("❌ Ошибка: введите целое число!")

print(f"""
=================================
  ВВЕДИ {chats_count} ID ЧАТА(ОВ)
=================================

введи username групп/супергрупп (без @, пример: burmaldancess)

""")






# Список для хранения чатов
chats = []

for i in range(chats_count):
    while True:
        chat_input = input(f"\nВведите username чата #{i+1}: ").strip()
        
        if chat_input:
            # Пытаемся преобразовать в число, если это возможно
            try:
                # Если строка похожа на число (включая отрицательное)
                chat_id = int(chat_input)
            except ValueError:
                # Если не число - оставляем как строку (username)
                chat_id = chat_input
            
            # Дополнительно: можно спросить message_thread_id для форумов
            use_thread = input(f"  Для чата #{i+1} указать ID темы/форума? (y/n): ").lower()
            thread_id = None
            if use_thread == 'y':
                try:
                    thread_id = int(input("    Введи id темы/форума: "))
                except ValueError:
                    print("     Неверный ID, тема не будет указана")
            
            chats.append({
                'chat_id': chat_id,
                'thread_id': thread_id
            })
            break
        else:
            print(" ID чата не может быть пустым")




# Показываем список чатов для проверки
print("\n" + "=" * 50)
print("СПИСОК ЧАТОВ ДЛЯ ОТПРАВКИ:")
print("=" * 50)
for i, chat in enumerate(chats, 1):
    thread_info = f", тема: {chat['thread_id']}" if chat['thread_id'] else ""
    print(f"  {i}. {chat['chat_id']}{thread_info}")
print("=" * 50)

confirm = input("\nПродолжить отправку? (y/n): ").lower()
if confirm != 'y':
    print("ну и хуй с тобой")
    sys.exit()

# ========= КОНЕЦ НОВОЙ ЧАСТИ =========




sleep_time = int(input("""
=====================================
== введи интервал между отправкой  ==
== сообщений (в секундах, 1 число) ==
=====================================

↓↓↓↓↓       
"""))




# Создаём список медиа
list_media = []
for i in range(1, quantity_photos + 1):
    photo_path = f"img/{i}.jpg"
    if not os.path.exists(photo_path):
        print(f"❌ Ошибка: Файл не найден - {photo_path}")
        print("Убедись, что папка 'img' существует и содержит файлы 1.jpg, 2.jpg и т.д.")
        input("Нажми Enter для выхода...")
        sys.exit(1)
    
    if i == 1:
        list_media.append(InputMediaPhoto(photo_path, caption=cap_photo, parse_mode=ParseMode.HTML))
    else:
        list_media.append(InputMediaPhoto(photo_path))





async def main():
    async with Client(name='test', api_id=api_id, api_hash=api_hash) as client:
        print("\n скрипт запущен, отправка идет... \n")
        
        while True:
            # Отправка во все выбранные чаты
            for i, chat in enumerate(chats, 1):
                try:

                    await client.send_media_group(
                        chat_id=chat['chat_id'],
                        media=list_media,
                        message_thread_id=chat['thread_id'] if chat['thread_id'] else None
                    )
                    
                    
                except Exception as e:
                    print(f"""
                          Ошибка при отправке в {chat['chat_id']}: {e}, 
                          
                          попробуй перезапустить, если не робит пиши мне 
                          """)

                           
                    
            await asyncio.sleep(sleep_time)

asyncio.run(main())