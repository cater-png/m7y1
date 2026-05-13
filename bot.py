import telebot,os
from lodgekt import detekeat,analyze_objects
bot=telebot.TeleBot("8300501200:AAERaU4GcWnIkmAM3PBgD4x_WIEtAy6-GRs")

@bot.message_handler(commands=['start'])
def start(message):
        bot.reply_to(message,'привет')

@bot.message_handler(content_types=['photo'])
def eat(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1] 
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name,'wb') as new_file:
        new_file.write(downloaded_file)  
    res=detekeat(file_name)
    res2=analyze_objects(res)
    bot.reply_to(message,res2)


@bot.message_handler(func=lambda message: True)
def echo_all(message):
        bot.reply_to(message, message.text)



bot.polling()