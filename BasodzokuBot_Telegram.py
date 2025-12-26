import telebot

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import openpyxl

bot = telebot.TeleBot('7288119281:AAFTBIgfNhwegkVrBwJDrSalKfQVE1gB3qE')

@bot.message_handler(commands=['categories'])
def categories(message):
    bot.send_message(message.chat.id, 'Здесь представлены возможные категории расходов:\n<b>Обязательные расходы:</b>\n - Оплата комунальных услуг/общажных (общага, общежитие, жкх, комуналка)\n - Продукты (еда, фуд)', parse_mode='html')
# @bot.message_handler(commands=['stat'])
# def statistics(message):

# @bot.message_handler(commands=['parser'])
# def main(message):
#     maxi1 = 0
#     maxi2 = -1
#     maxi3 = -2
#     driver = webdriver.Chrome()
#     bot.send_message(message.chat.id, 'Номер Цена Бонус% Бонус Производитель Модель Страница')
#     cou = 0
#     for page in range(1, 1137):
#         tmp_in = cou
#         sp_price = []
#         sp_bonus = []
#         sp_bonus_price = []
#         sp_name = []
#         sp_surname = []
#         url = f"https://megamarket.ru/catalog/smartfony/page-{page}/"
#         driver.get(url)
#         block_telefonov = driver.find_element(By.CLASS_NAME, "catalog-items-list").text
#         list_info = block_telefonov.split('\n')
#         flag = True
#         for index in range(len(list_info)):
#             if ('₽' in list_info[index]) and ("в мес" not in list_info[index]) and ('Скидка' not in list_info[index + 1]) and flag:
#                 cou += 1
#                 sp_price.append(list_info[index])
#                 tmp_price = sp_price[-1][:-1].split(' ')
#                 tmp_price = int(''.join(tmp_price))
#                 if '%' in list_info[index+1]:
#                     sp_bonus.append(f'{list_info[index+1]} + 2%')
#                     sp_bonus_price.append(tmp_price*(int(list_info[index+1][:-1])+2)//100)
#                 else:
#                     sp_bonus.append(f'2 %')
#                     sp_bonus_price.append(tmp_price*2//100)
#                 flag = False
#             if 'Смартфон' in list_info[index]:
#                 name = list_info[index][9:list_info[index].find(' ', list_info[index].find(' ') + 1)]
#                 surname = list_info[index][list_info[index].find(' ', list_info[index].find(' ') + 1):]
#                 sp_name.append(name)
#                 sp_surname.append(surname)
#                 flag = True
#         for index in range(tmp_in + 2, len(sp_price) + tmp_in + 2):
#             try:
#                 tmp = sp_price[index-2 - tmp_in]
#                 if sp_bonus[index-2 - tmp_in]
#                 bot.send_message(message.chat.id, f'{index - 1} {sp_price[index-2 - tmp_in]} {sp_bonus[index-2 - tmp_in]} {sp_bonus_price[index-2 - tmp_in]} {sp_name[index-2 - tmp_in]} {sp_surname[index-2 - tmp_in]} {page}')
#             except:
#                 continue

@bot.message_handler(commands=['stop'])
def stop(message):
    bot.send_message(message.chat.id, 'Бот был выключен')
    bot.stop_bot()

@bot.message_handler(commands=['start']) # при вводе команды commands=[...]
def main(message):
    bot.send_message(message.chat.id, f'Привет, {message.from_user.username} \nЯ являюсь тестовым ботом пользователя @basodzoku \nПока что я ничего не умею :)')

@bot.message_handler(commands=['help'])
def main(message):
    bot.send_message(message.chat.id, 'Help information')

bot.polling(non_stop=True)