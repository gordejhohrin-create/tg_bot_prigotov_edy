import os
import time

import telebot

from food_ai import (
    detect_products,
    choose_recipe,
    PRODUCT_NAMES
)


# ВСТАВЬ СЮДА НОВЫЙ ТОКЕН
bot = telebot.TeleBot(
    "8940947891:AAHfblVZzMyXHYw84_djEygxlP-wUAGc0Fk"
)


@bot.message_handler(
    commands=["start"]
)
def send_welcome(message):

    bot.reply_to(
        message,
        "Привет! 👋\n\n"
        "Я Food AI бот.\n"
        "Отправь мне фотографию продуктов, "
        "а я попробую определить, "
        "что из них можно приготовить."
    )


@bot.message_handler(
    content_types=["photo"]
)
def handle_photo(message):

    bot.reply_to(
        message,
        "Фото получил 📸\n"
        "Сейчас попробую найти продукты..."
    )


    # Берём фотографию
    # в лучшем качестве
    photo = message.photo[-1]


    # Получаем информацию
    # о фотографии
    file_info = bot.get_file(
        photo.file_id
    )


    # Скачиваем фотографию
    downloaded_file = bot.download_file(
        file_info.file_path
    )


    # Создаём папку images,
    # если её ещё нет
    os.makedirs(
        "images",
        exist_ok=True
    )


    # Создаём уникальное имя
    file_name = (
        "images/"
        + str(message.chat.id)
        + "_"
        + str(int(time.time()))
        + ".jpg"
    )


    # Сохраняем файл
    with open(
        file_name,
        "wb"
    ) as new_file:

        new_file.write(
            downloaded_file
        )


    try:

        # -------------------------
        # НЕЙРОСЕТЬ
        # -------------------------

        products = detect_products(
            file_name
        )


        # Если ничего не найдено
        if not products:

            bot.reply_to(
                message,
                "Я не смог распознать продукты 😔\n"
                "Попробуй сделать фото ближе "
                "и при хорошем освещении."
            )

            return


        # Переводим названия
        # на русский
        russian_products = []

        for product in products:

            russian_name = PRODUCT_NAMES.get(
                product,
                product
            )

            russian_products.append(
                russian_name
            )


        products_text = ", ".join(
            russian_products
        )


        # Подбираем рецепт
        recipe = choose_recipe(
            products
        )


        # Отправляем результат
        bot.reply_to(
            message,
            "Я нашёл продукты:\n"
            + products_text
            + "\n\n"
            + recipe
        )


    except Exception as error:

        print(
            "Ошибка:",
            error
        )

        bot.reply_to(
            message,
            "Произошла ошибка при анализе изображения."
        )


if __name__ == "__main__":
    print("Бот запущен!")
    bot.infinity_polling(skip_pending=True)