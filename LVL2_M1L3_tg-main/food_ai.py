import torch

from PIL import Image

from transformers import (
    AutoProcessor,
    AutoModelForZeroShotObjectDetection
)


MODEL_ID = "IDEA-Research/grounding-dino-tiny"


# Загружаем процессор
processor = AutoProcessor.from_pretrained(
    MODEL_ID
)


# Загружаем модель
model = AutoModelForZeroShotObjectDetection.from_pretrained(
    MODEL_ID
)


# Список продуктов,
# которые модель будет искать
PRODUCTS = [
    "egg",
    "cheese",
    "tomato",
    "bread",
    "potato",
    "onion",
    "milk",
    "chicken",
    "apple",
    "banana"
]


# Перевод продуктов на русский
PRODUCT_NAMES = {
    "egg": "яйцо",
    "cheese": "сыр",
    "tomato": "помидор",
    "bread": "хлеб",
    "potato": "картофель",
    "onion": "лук",
    "milk": "молоко",
    "chicken": "курица",
    "apple": "яблоко",
    "banana": "банан"
}


def detect_products(image_path):

    # Открываем изображение
    image = Image.open(
        image_path
    ).convert("RGB")


    # Grounding DINO получает:
    # 1. картинку
    # 2. список объектов для поиска
    inputs = processor(
        images=image,
        text=[PRODUCTS],
        return_tensors="pt"
    )


    # Отключаем обучение,
    # нам нужен только inference
    with torch.no_grad():

        outputs = model(
            **inputs
        )


    # Обрабатываем ответ модели
    results = processor.post_process_grounded_object_detection(
        outputs,
        inputs.input_ids,
        threshold=0.30,
        text_threshold=0.25,
        target_sizes=[
            (
                image.height,
                image.width
            )
        ]
    )


    detected = []


    # Получаем найденные названия
    for label in results[0]["text_labels"]:

        if label not in detected:

            detected.append(
                label
            )


    return detected


def choose_recipe(products):

    # Превращаем список во множество,
    # чтобы удобно проверять наличие продуктов
    products = set(products)


    if {
        "egg",
        "cheese",
        "tomato"
    }.issubset(products):

        return (
            "Можно приготовить омлет "
            "с сыром и помидорами 🍳\n\n"
            "1. Взбей яйца.\n"
            "2. Нарежь помидоры.\n"
            "3. Добавь сыр.\n"
            "4. Обжарь всё на сковороде."
        )


    elif {
        "egg"
    }.issubset(products):

        return (
            "Можно приготовить "
            "яичницу 🍳\n\n"
            "1.Возьми яйца.\n"
            "2.налей на сковороду немного масла\n"
            "3.разбей яйца на сковороду.\n"
            "4.добавь соль и перец."
            "5.обжарь до готовности."
        )    

    elif {
        "bread",
        "milk"
    }.issubset(products):

        return (
            "Можно приготовить "
            "соленый бутерброд с молоком🥪\n\n"
            "1.возьми хлеб и молоко.\n"
            "2.налей молока в стакан, а хлеб нарежь на ломтики.\n"
            "3.посоли хлеб.\n"
            "4.обмакни хлеб в молоко и съешь.")

    elif {
        "bread",
        "cheese",
        "tomato"
    }.issubset(products):

        return (
            "Можно приготовить "
            "горячие бутерброды 🥪\n\n"
            "1. Возьми хлеб.\n"
            "2. Положи сверху помидор.\n"
            "3. Добавь сыр.\n"
            "4. Запеки несколько минут."
        )


    elif {
        "potato",
        "onion"
    }.issubset(products):

        return (
            "Можно приготовить "
            "жареную картошку 🥔\n\n"
            "1. Нарежь картофель.\n"
            "2. Нарежь лук.\n"
            "3. Обжарь всё до готовности."
        )


    elif {
        "chicken",
        "potato"
    }.issubset(products):

        return (
            "Можно приготовить "
            "курицу с картофелем 🍗\n\n"
            "1. Нарежь картофель.\n"
            "2. Подготовь курицу.\n"
            "3. Добавь специи.\n"
            "4. Запеки в духовке."
        )


    elif {
        "apple",
        "banana"
    }.issubset(products):

        return (
            "Можно приготовить "
            "фруктовый салат 🍎🍌\n\n"
            "Нарежь яблоко и банан "
            "и перемешай."
        )


    else:

        return (
            "Я распознал продукты, "
            "но пока не знаю подходящий рецепт."
        )