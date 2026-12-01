import random
import re
import sqlite3
import os
import urllib.request
import urllib.error
from pathlib import Path
import streamlit as st
from situation_curriculum import get_lesson, get_dialogue

DB_PATH = Path(__file__).parent / "my_english_progress.db"

# Шаблоны подобраны по смыслу; новые упражнения получаются из их комбинаций.
BANK = {
    "О себе": {
        "subtopics": ["Знакомство и общая информация", "Возраст", "Страна и город", "Моя семья", "Внешность и цвет глаз", "Части тела", "Навыки и умения", "Профессия и опыт", "Языки", "Интересы", "Характер", "Планы и цели"],
        "items": [
            ("My name is {name}.", "Меня зовут {name_ru}.", "My name is — способ назвать своё имя.", [("Kholmat","Холмат"),("John","Джон"),("Ali","Али")]),
            ("I am {age} years old.", "Мне {age_ru} лет.", "I am ... years old — так говорят о возрасте.", [("twenty","двадцать"),("thirty","тридцать"),("thirty-seven","тридцать семь"),("forty","сорок")]),
            ("I am from {country}.", "Я из {country_ru}.", "I am from — я из.", [("Uzbekistan","Узбекистана"),("Kazakhstan","Казахстана"),("Turkey","Турции")]),
            ("I live in {city}.", "Я живу в {city_ru}.", "I live — я живу; in ставится перед городом.", [("Chirchik","Чирчике"),("Tashkent","Ташкенте"),("Samarkand","Самарканде"),("London","Лондоне")]),
            ("There are {number} people in my family.", "В моей семье {number_ru} человек.", "There are — есть несколько людей или предметов.", [("four","четыре"),("five","пять"),("six","шесть")]),
            ("I have {number} children.", "У меня {number_ru} детей.", "I have — у меня есть.", [("one","один"),("two","двое"),("three","трое")]),
            ("My eyes are {colour}.", "Мои глаза {colour_ru}.", "Eyes — несколько, поэтому используем are.", [("brown","карие"),("blue","голубые"),("green","зелёные"),("grey","серые"),("hazel","ореховые")]),
            ("I have {colour} eyes.", "У меня {colour_ru} глаза.", "I have — у меня есть; цвет ставится перед eyes.", [("brown","карие"),("blue","голубые"),("green","зелёные"),("grey","серые")]),
            ("My hair is {hair}.", "Мои волосы {hair_ru}.", "Hair обычно употребляется как одно целое, поэтому is.", [("black","чёрные"),("brown","коричневые"),("blonde","светлые"),("grey","седые")]),
            ("I have a {body_part}.", "У меня есть {body_part_ru}.", "I have — у меня есть; a ставится перед одним предметом.", [("head","голова"),("nose","нос"),("mouth","рот"),("hand","рука"),("leg","нога")]),
            ("These are my {body_parts}.", "Это мои {body_parts_ru}.", "These are — это несколько предметов.", [("eyes","глаза"),("ears","уши"),("hands","руки"),("feet","ступни")]),
            ("I can {skill}.", "Я умею {skill_ru}.", "I can — я умею; после can глагол без окончания.", [("drive a car","водить машину"),("cook","готовить"),("use a computer","пользоваться компьютером"),("make videos","делать видео")]),
            ("I speak {language}.", "Я говорю на {language_ru}.", "I speak — я говорю на каком-либо языке.", [("Uzbek","узбекском языке"),("Russian","русском языке"),("English","английском языке")]),
            ("I work as a {job}.", "Я работаю {job_ru}.", "I work as — я работаю кем-то.", [("driver","водителем"),("teacher","учителем"),("builder","строителем"),("cook","поваром")]),
            ("In my free time, I like {hobby}.", "В свободное время мне нравится {hobby_ru}.", "I like — мне нравится.", [("reading","читать"),("walking","гулять"),("watching films","смотреть фильмы"),("learning English","учить английский")]),
            ("I want to improve my English.", "Я хочу улучшить свой английский.", "I want to — я хочу; после to ставится глагол.", []),
            ("What is your name?", "Как тебя зовут?", "Вопрос об имени.", []),
            ("How old are you?", "Сколько тебе лет?", "How old — сколько лет; are используется с you.", []),
            ("Where are you from?", "Откуда ты?", "Where — где; from — откуда.", []),
            ("Where do you live?", "Где ты живёшь?", "Вопрос о месте проживания.", []),
            ("Are you married?", "Ты женат / замужем?", "Are ставится в начале вопроса с you.", []),
            ("Do you have children?", "У тебя есть дети?", "Do you have — вопрос «у тебя есть?»", []),
            ("What colour are your eyes?", "Какого цвета у тебя глаза?", "What colour — какого цвета; are относится к eyes.", []),
            ("What colour is your hair?", "Какого цвета у тебя волосы?", "Hair здесь употребляется как одно целое.", []),
            ("Can you drive a car?", "Ты умеешь водить машину?", "Can ставится перед человеком; drive после can без окончания.", []),
            ("What can you do?", "Что ты умеешь делать?", "Вопрос о навыках.", []),
            ("What do you do?", "Кем ты работаешь? / Чем занимаешься?", "Вопрос о работе или занятии.", []),
            ("What languages do you speak?", "На каких языках ты говоришь?", "Do помогает задать вопрос; speak остаётся без окончания.", []),
            ("What do you like doing in your free time?", "Что тебе нравится делать в свободное время?", "Вопрос об интересах.", []),
            ("Why are you learning English?", "Почему ты учишь английский?", "Why — почему; are learning — учишь сейчас.", [])
        ]
    },
    "На работе": {
        "subtopics": ["Общение с коллегами", "Разговор с начальником", "Рабочие задания", "График и смены", "Проблемы на работе"],
        "items": [
            ("My {role} helps me.", "Мой {role_ru} помогает мне.", "Present Simple: когда говорим об одном человеке, к глаголу часто добавляем -s.", [("colleague","коллега"),("manager","начальник"),("supervisor","руководитель")]),
            ("I work with my {role}.", "Я работаю со своим {role_ru}.", "I work — я работаю; with означает «с кем-то».", [("colleague","коллегой"),("team","командой"),("manager","руководителем")]),
            ("I need help with this task.", "Мне нужна помощь с этим заданием.", "I need — мне нужно; help with — помощь с чем-либо.", []),
            ("I have finished the task.", "Я закончил задание.", "Have finished показывает, что задание уже завершено.", []),
            ("What time does the shift start?", "Во сколько начинается смена?", "В вопросе о расписании используем does + start без окончания.", []),
            ("I start work at {time}.", "Я начинаю работу {time_ru}.", "I start — я начинаю; at ставится перед точным временем.", [("eight","в восемь"),("nine","в девять"),("seven","в семь")]),
            ("Could you show me how to do this?", "Не могли бы вы показать мне, как это сделать?", "Could you — вежливая просьба; how to do — как сделать.", []),
            ("I will check the {thing}.", "Я проверю {thing_ru}.", "Will + начальная форма глагола помогает говорить о будущем.", [("schedule","расписание"),("document","документ"),("report","отчёт")]),
            ("Please tell me what I should do next.", "Пожалуйста, скажите мне, что мне делать дальше.", "Should do — следует сделать; после should глагол без окончания.", [])
        ]
    },
    "Поиск работы": {
        "subtopics": ["Поиск вакансии", "Условия работы", "Зарплата", "График", "Отклик на вакансию"],
        "items": [
            ("I am looking for a {job}.", "Я ищу {job_ru}.", "I am looking — я сейчас ищу; look for означает «искать».", [("full-time job","работу на полный день"),("part-time job","работу на неполный день"),("permanent job","постоянную работу")]),
            ("I have experience as a {job}.", "У меня есть опыт работы {job_ru}.", "I have experience — у меня есть опыт; as указывает профессию.", [("driver","водителем"),("mechanic","механиком"),("cook","поваром")]),
            ("How much is the salary?", "Сколько составляет зарплата?", "How much — сколько; вопрос о сумме.", []),
            ("I can start {time}.", "Я могу начать {time_ru}.", "Can + start: после can глагол идёт без окончания.", [("tomorrow","завтра"),("next Monday","в следующий понедельник"),("next week","на следующей неделе")]),
            ("Is this position still available?", "Эта вакансия ещё открыта?", "Is ставится в начале вопроса.", []),
            ("I would like to apply for this job.", "Я хотел бы подать заявку на эту работу.", "Would like to — вежливое «хотел бы»; apply for — подавать заявку.", [])
        ]
    },
    "Собеседование": {
        "subtopics": ["Знакомство", "Рассказ о себе", "Опыт работы", "Навыки", "Вопросы работодателю"],
        "items": [
            ("My name is {name}.", "Меня зовут {name_ru}.", "My name is — устойчивый способ представиться.", [("Kholmat","Холмат"),("John","Джон"),("Ali","Али")]),
            ("I am from {place}.", "Я из {place_ru}.", "I am from — я из; после from называем место.", [("Uzbekistan","Узбекистана"),("Chirchik","Чирчика"),("Tashkent","Ташкента")]),
            ("I have {number} years of experience.", "У меня {number_ru} опыта работы.", "I have — у меня есть; years of experience — лет опыта.", [("two","два года"),("three","три года"),("five","пять лет")]),
            ("I can work in a team.", "Я умею работать в команде.", "Can + work: после can глагол не получает окончание -s.", []),
            ("Why do you want this job?", "Почему вы хотите эту работу?", "В вопросе Present Simple с you используем do.", []),
            ("Could you tell me about the working hours?", "Не могли бы вы рассказать мне о рабочем графике?", "Could you — вежливая просьба; tell me about — рассказать мне о.", [])
        ]
    },
    "В магазине": {
        "subtopics": ["Поиск товара", "Цена и оплата", "Размер и цвет", "Возврат товара"],
        "items": [
            ("How much is this {item}?", "Сколько стоит этот {item_ru}?", "How much is — вопрос о цене.", [("shirt","рубашка"),("phone","телефон"),("bag","сумка")]),
            ("I am looking for {item}.", "Я ищу {item_ru}.", "I am looking for — я ищу; look for — устойчивое выражение.", [("a jacket","куртку"),("shoes","обувь"),("a phone","телефон")]),
            ("Can I pay by card?", "Можно оплатить картой?", "Can I — могу ли я; pay by card — платить картой.", []),
            ("Do you have a larger size?", "У вас есть размер побольше?", "Do you have — вопрос «у вас есть»; larger — побольше.", []),
            ("I would like to return this item.", "Я хотел бы вернуть этот товар.", "Would like to — вежливое «хотел бы».", [])
        ]
    },
    "На улице": {
        "subtopics": ["Как найти дорогу", "Вопрос прохожему", "Ориентиры", "Помощь на улице"],
        "items": [
            ("Excuse me, where is the {place}?", "Извините, где находится {place_ru}?", "Where is — вопрос о местонахождении.", [("bus stop","автобусная остановка"),("bank","банк"),("station","станция")]),
            ("How can I get to the {place}?", "Как мне добраться до {place_ru}?", "How can I get to — как мне добраться до.", [("station","станции"),("city centre","центра города"),("hospital","больницы")]),
            ("Go straight and turn {direction}.", "Идите прямо и поверните {direction_ru}.", "Go и turn — команды; глагол стоит в начальной форме.", [("left","налево"),("right","направо")]),
            ("Is it far from here?", "Это далеко отсюда?", "Is it — вопрос «это ...?»; far — далеко.", [])
        ]
    },
    "На транспорте": {
        "subtopics": ["Автобус и остановка", "Покупка билета", "Маршрут", "Поезд и метро"],
        "items": [
            ("Does this bus go to the {place}?", "Этот автобус идёт до {place_ru}?", "Does + bus + go: после does глагол go без окончания.", [("city centre","центра города"),("airport","аэропорта"),("station","станции")]),
            ("Where should I get off?", "Где мне следует выйти?", "Should + get off: после should глагол без окончания.", []),
            ("How much is a ticket to the {place}?", "Сколько стоит билет до {place_ru}?", "How much is — вопрос о цене.", [("airport","аэропорта"),("city centre","центра города"),("station","станции")]),
            ("I need to get off at the next stop.", "Мне нужно выйти на следующей остановке.", "Need to + глагол означает «нужно что-то сделать».", [])
        ]
    },
    "С другом": {
        "subtopics": ["Планы", "Повседневный разговор", "Приглашение", "Совместные дела"],
        "items": [
            ("What are you doing {time}?", "Что ты делаешь {time_ru}?", "What are you doing — вопрос о том, что происходит сейчас.", [("today","сегодня"),("tonight","сегодня вечером"),("tomorrow","завтра")]),
            ("Would you like to have coffee?", "Ты хотел бы выпить кофе?", "Would you like to — вежливое предложение.", []),
            ("I will call you later.", "Я позвоню тебе позже.", "Will + call — действие в будущем.", []),
            ("Let's meet at {time}.", "Давай встретимся {time_ru}.", "Let's + глагол — предложение сделать что-то вместе.", [("six","в шесть"),("seven","в семь"),("eight","в восемь")])
        ]
    },
    "В ресторане": {
        "subtopics": ["Заказ еды", "Напитки", "Просьба к официанту", "Оплата счёта"],
        "items": [
            ("Could I see the menu, please?", "Можно посмотреть меню, пожалуйста?", "Could I — вежливая просьба.", []),
            ("I would like {item}, please.", "Я бы хотел {item_ru}, пожалуйста.", "Would like — вежливое «хотел бы».", [("a cup of tea","чашку чая"),("a glass of water","стакан воды"),("the chicken","курицу")]),
            ("Could we have the bill, please?", "Можно нам счёт, пожалуйста?", "Could we have — вежливая просьба «можно нам».", []),
            ("The food is very good.", "Еда очень вкусная.", "The food — еда; is используется с одним предметом.", [])
        ]
    },
    "На прогулке": {
        "subtopics": ["Планы на прогулку", "Погода", "Парк и город", "Встреча"],
        "items": [
            ("The weather is {weather} today.", "Сегодня погода {weather_ru}.", "The weather is — погода ...; с weather используем is.", [("sunny","солнечная"),("warm","тёплая"),("cloudy","облачная")]),
            ("Let's walk in the {place}.", "Давай прогуляемся в {place_ru}.", "Let's + walk — предложение сделать что-то вместе.", [("park","парке"),("city centre","центре города"),("garden","саду")]),
            ("Do you want to go for a walk?", "Ты хочешь пойти погулять?", "Do you want — вопрос с do и начальной формой want.", [])
        ]
    },
    "Знакомство": {
        "subtopics": ["Первое знакомство", "Имя и страна", "Работа и интересы", "Вежливые вопросы"],
        "items": [
            ("What is your name?", "Как тебя зовут?", "What is — вопрос «как / что» с формой is.", []),
            ("Where are you from?", "Откуда ты?", "Where are — вопрос о происхождении; are используется с you.", []),
            ("What do you do?", "Кем ты работаешь? / Чем занимаешься?", "Вопрос о профессии или обычной деятельности.", []),
            ("Nice to meet you.", "Приятно познакомиться.", "Устойчивая фраза при знакомстве.", [])
        ]
    },
    "В аэропорту": {
        "subtopics": ["Регистрация", "Паспортный контроль", "Посадка", "Багаж"],
        "items": [
            ("Where is the check-in desk?", "Где стойка регистрации?", "Where is — вопрос о местонахождении.", []),
            ("Here is my passport.", "Вот мой паспорт.", "Here is — вот; так показывают или передают предмет.", []),
            ("What time does boarding start?", "Во сколько начинается посадка?", "После does используем начальную форму start.", []),
            ("Where can I collect my luggage?", "Где я могу получить свой багаж?", "Can + collect — могу получить; после can глагол без окончания.", [])
        ]
    },
    "В гостинице": {
        "subtopics": ["Заселение", "Бронирование", "Услуги гостиницы", "Выезд"],
        "items": [
            ("I have a reservation.", "У меня есть бронирование.", "I have — у меня есть.", []),
            ("Is breakfast included?", "Завтрак включён?", "Is ставится перед breakfast, чтобы задать вопрос.", []),
            ("What time is check-out?", "Во сколько выезд?", "What time is — вопрос о времени.", []),
            ("Could I have the room key, please?", "Можно мне ключ от номера, пожалуйста?", "Could I have — вежливая просьба.", [])
        ]
    },
    "С семьёй": {
        "subtopics": ["Дома", "С детьми", "Семейные планы", "Домашние дела"],
        "items": [
            ("I am helping my {person}.", "Я помогаю своему {person_ru}.", "I am helping — я сейчас помогаю; am + глагол-ing.", [("son","сыну"),("daughter","дочери"),("wife","жене")]),
            ("We are having dinner together.", "Мы ужинаем вместе.", "We are having — мы сейчас ужинаем.", []),
            ("My {person} is at home.", "Мой {person_ru} дома.", "С одним человеком или предметом используем is.", [("son","сын"),("brother","брат"),("father","отец")]),
            ("What time do the children come home?", "Во сколько дети возвращаются домой?", "Do используется в вопросе с множественным числом children.", [])
        ]
    },
    "У врача": {
        "subtopics": ["Запись на приём", "Описание самочувствия", "Вопросы врача", "Аптека"],
        "items": [
            ("I have a headache.", "У меня болит голова.", "I have — у меня есть; headache — головная боль.", []),
            ("I do not feel well.", "Я плохо себя чувствую.", "Do not + feel — отрицание в Present Simple.", []),
            ("How long have you had this problem?", "Как давно у вас эта проблема?", "How long — как долго; have had — состояние продолжается до настоящего момента.", []),
            ("I need to see a doctor.", "Мне нужно обратиться к врачу.", "Need to + see — нужно обратиться / увидеть.", [])
        ]
    },
    "По телефону": {
        "subtopics": ["Позвонить человеку", "Оставить сообщение", "Попросить повторить", "Рабочий звонок"],
        "items": [
            ("Can I speak to {person}, please?", "Можно поговорить с {person_ru}, пожалуйста?", "Can I speak to — можно поговорить с.", [("the manager","менеджером"),("John","Джоном"),("the doctor","врачом")]),
            ("I will call you back.", "Я перезвоню тебе.", "Will + call back — перезвоню в будущем.", []),
            ("Could you speak more slowly, please?", "Не могли бы вы говорить медленнее, пожалуйста?", "Could you — вежливая просьба; speak — говорить.", []),
            ("The line is very bad.", "Связь очень плохая.", "The line is — связь; is используется с одним предметом.", [])
        ]
    },
    "На стройке": {
        "subtopics": ["Инструменты", "Задания", "Безопасность", "Общение с бригадой"],
        "items": [
            ("Where is the {item}?", "Где {item_ru}?", "Where is — вопрос о местонахождении.", [("hammer","молоток"),("ladder","лестница"),("drill","дрель")]),
            ("Please bring the {item}.", "Пожалуйста, принеси {item_ru}.", "Bring — просьба-команда; глагол в начальной форме.", [("hammer","молоток"),("ladder","лестницу"),("tools","инструменты")]),
            ("We must wear safety helmets.", "Мы должны носить защитные каски.", "Must + wear — должны носить; после must глагол без окончания.", []),
            ("Is this area safe?", "Эта зона безопасна?", "Is ставится перед this area в вопросе.", [])
        ]
    },
    "Покупка одежды": {
        "subtopics": ["Размер", "Цвет", "Примерка", "Оплата и возврат"],
        "items": [
            ("Do you have this shirt in {colour}?", "У вас есть эта рубашка {colour_ru} цвета?", "Do you have — вопрос «у вас есть».", [("black","чёрного"),("blue","синего"),("white","белого")]),
            ("Can I try it on?", "Можно мне это примерить?", "Can I — могу ли я; try on — примерить.", []),
            ("It is too small for me.", "Она слишком мала для меня.", "Too small — слишком маленькая; for me — для меня.", []),
            ("Do you have a larger size?", "У вас есть размер побольше?", "Larger — сравнительная форма от large.", [])
        ]
    },
    "Учёба": {
        "subtopics": ["Урок", "Домашнее задание", "Вопрос учителю", "Экзамен"],
        "items": [
            ("I do not understand this question.", "Я не понимаю этот вопрос.", "Do not understand — не понимаю; отрицание в Present Simple.", []),
            ("Could you explain this rule, please?", "Не могли бы вы объяснить это правило?", "Could you — вежливая просьба.", []),
            ("I have finished my homework.", "Я закончил домашнее задание.", "Have finished — уже закончил; результат важен сейчас.", []),
            ("When is the next lesson?", "Когда следующий урок?", "When is — вопрос о времени.", [])
        ]
    },
    "В банке": {
        "subtopics": ["Открытие счёта", "Карта", "Перевод денег", "Вопрос сотруднику"],
        "items": [
            ("I would like to open an account.", "Я хотел бы открыть счёт.", "Would like to — вежливое «хотел бы».", []),
            ("Can I pay by card?", "Можно оплатить картой?", "Can I — могу ли я; pay — платить.", []),
            ("I need to transfer some money.", "Мне нужно перевести немного денег.", "Need to + transfer — нужно перевести.", []),
            ("Where can I find the cash machine?", "Где я могу найти банкомат?", "Can + find — могу найти; после can глагол без окончания.", [])
        ]
    },
    "Поиск квартиры": {
        "subtopics": ["Просмотр квартиры", "Цена аренды", "Условия", "Договор"],
        "items": [
            ("Is the apartment still available?", "Квартира ещё свободна?", "Is ставится в начале вопроса.", []),
            ("How much is the rent?", "Сколько стоит аренда?", "How much is — вопрос о сумме.", []),
            ("Are bills included in the rent?", "Коммунальные платежи включены в аренду?", "Are используется с множественным числом bills.", []),
            ("I would like to see the apartment.", "Я хотел бы посмотреть квартиру.", "Would like to — вежливое «хотел бы».", [])
        ]
    }
}


# Explicit links from each subtopic to a matching legacy A1/A2 template.
# None means the old bank has no trustworthy matching exercise; do not guess.
SUBTOPIC_TEMPLATE_MAP = {
    "О себе": {"Знакомство и общая информация": 0, "Возраст": 1, "Страна и город": 2, "Моя семья": 4, "Внешность и цвет глаз": 6, "Части тела": 9, "Навыки и умения": 11, "Профессия и опыт": 13, "Языки": 12, "Интересы": 14, "Характер": None, "Планы и цели": 15},
    "На работе": {"Общение с коллегами": 1, "Разговор с начальником": 6, "Рабочие задания": 2, "График и смены": 4, "Проблемы на работе": 8},
    "Поиск работы": {"Поиск вакансии": 0, "Условия работы": None, "Зарплата": 2, "График": None, "Отклик на вакансию": 5},
    "Собеседование": {"Знакомство": 0, "Рассказ о себе": None, "Опыт работы": 2, "Навыки": 3, "Вопросы работодателю": 5},
    "В магазине": {"Поиск товара": 1, "Цена и оплата": 2, "Размер и цвет": 3, "Возврат товара": 4},
    "На улице": {"Как найти дорогу": 1, "Вопрос прохожему": 0, "Ориентиры": 2, "Помощь на улице": None},
    "На транспорте": {"Автобус и остановка": 0, "Покупка билета": 2, "Маршрут": 1, "Поезд и метро": None},
    "С другом": {"Планы": 0, "Повседневный разговор": None, "Приглашение": 1, "Совместные дела": 3},
    "В ресторане": {"Заказ еды": 0, "Напитки": 1, "Просьба к официанту": 0, "Оплата счёта": 2},
    "На прогулке": {"Планы на прогулку": 2, "Погода": 0, "Парк и город": 1, "Встреча": None},
    "Знакомство": {"Первое знакомство": 3, "Имя и страна": 1, "Работа и интересы": 2, "Вежливые вопросы": 0},
    "В аэропорту": {"Регистрация": 0, "Паспортный контроль": 1, "Посадка": 2, "Багаж": 3},
    "В гостинице": {"Заселение": 0, "Бронирование": 0, "Услуги гостиницы": 1, "Выезд": 2},
    "С семьёй": {"Дома": 2, "С детьми": 3, "Семейные планы": 1, "Домашние дела": 0},
    "У врача": {"Запись на приём": 3, "Описание самочувствия": 0, "Вопросы врача": 2, "Аптека": None},
    "По телефону": {"Позвонить человеку": 0, "Оставить сообщение": 1, "Попросить повторить": 2, "Рабочий звонок": 3},
    "На стройке": {"Инструменты": 0, "Задания": 1, "Безопасность": 2, "Общение с бригадой": None},
    "Покупка одежды": {"Размер": 2, "Цвет": 0, "Примерка": 1, "Оплата и возврат": None},
    "Учёба": {"Урок": 3, "Домашнее задание": 2, "Вопрос учителю": 1, "Экзамен": 0},
    "В банке": {"Открытие счёта": 0, "Карта": 1, "Перевод денег": 2, "Вопрос сотруднику": 3},
    "Поиск квартиры": {"Просмотр квартиры": 3, "Цена аренды": 1, "Условия": 2, "Договор": None},
}


# B1: цельные, естественные задания по конкретной подтеме.
# Каждая запись содержит связное высказывание и подходящий к нему вопрос.
B1_BANK = {
    "О себе": [
        ("Знакомство и общая информация", "I have lived in Chirchiq for most of my life, so I know the city quite well.", "Я прожил в Чирчике большую часть жизни, поэтому хорошо знаю этот город.", "Present Perfect с for описывает период до настоящего момента; so связывает причину и результат.", "What do you like most about the place where you live?", "Что тебе больше всего нравится в месте, где ты живёшь?", "Вопрос What do you like most about...? просит назвать то, что нравится больше всего."),
        ("Возраст", "Although I am not very young, I still enjoy learning new things and trying new challenges.", "Хотя я уже не очень молод, мне всё ещё нравится узнавать новое и пробовать себя в новых задачах.", "Although вводит противопоставление; enjoy употребляется с глаголом на -ing.", "Has your attitude to learning changed as you have got older?", "Изменилось ли твоё отношение к учёбе с возрастом?", "Present Perfect спрашивает об изменениях за период до настоящего времени."),
        ("Страна и город", "My town has changed a lot in recent years, and new places have opened for local people.", "За последние годы мой город сильно изменился, и для местных жителей открылось много новых мест.", "Present Perfect описывает изменения за период, который продолжается до настоящего времени.", "What changes have you noticed in your town recently?", "Какие изменения ты недавно заметил в своём городе?", "Present Perfect используется, потому что речь о недавних изменениях с результатом сейчас."),
        ("Моя семья", "We try to spend time together at weekends, even when everyone has a busy schedule.", "Мы стараемся проводить время вместе по выходным, даже когда у всех плотный график.", "Try to do означает «стараться делать»; even when вводит ситуацию, которая не мешает основному действию.", "How do you usually spend time with your family?", "Как ты обычно проводишь время с семьёй?", "Present Simple используется для привычных действий."),
        ("Внешность и цвет глаз", "People in my family look quite different, although some of us have similar eyes and hair.", "Члены моей семьи выглядят довольно по-разному, хотя у некоторых из нас похожие глаза и волосы.", "Although соединяет две противопоставленные мысли; look здесь означает «выглядеть».", "Who in your family do you look like, and why?", "На кого из семьи ты похож и почему?", "Вопрос Who... do you look like? спрашивает о сходстве с человеком."),
        ("Части тела", "I injured my ankle while playing football, so I had to rest for several days.", "Я повредил лодыжку, играя в футбол, поэтому мне пришлось несколько дней отдыхать.", "Past Simple описывает законченное событие; while playing сокращает while I was playing.", "Have you ever had an injury that stopped you from doing something?", "У тебя когда-нибудь была травма, из-за которой ты не мог что-то делать?", "Present Perfect с ever спрашивает о жизненном опыте."),
        ("Навыки и умения", "I can solve everyday problems on my own, but I am always ready to learn a better way.", "Я могу самостоятельно решать повседневные проблемы, но всегда готов научиться делать это лучше.", "On my own означает «самостоятельно»; but соединяет противоположные идеи.", "Which skill would you most like to improve, and why?", "Какой навык ты больше всего хотел бы улучшить и почему?", "Would like to выражает желание; вопрос просит объяснить причину."),
        ("Профессия и опыт", "I have worked as a taxi driver, and this experience has taught me how to deal with different people.", "Я работал водителем такси, и этот опыт научил меня общаться с разными людьми.", "Present Perfect связывает прошлый опыт с настоящим; how to deal with означает «как справляться / общаться».", "What have you learned from your work experience?", "Чему ты научился благодаря своему рабочему опыту?", "Present Perfect спрашивает о приобретённом опыте."),
        ("Языки", "I can understand simple English, but I need more speaking practice to feel confident in conversations.", "Я могу понимать простой английский, но мне нужно больше разговорной практики, чтобы уверенно чувствовать себя в беседах.", "Need more practice объясняет потребность; to feel confident показывает цель.", "What do you find most difficult when you speak English?", "Что тебе труднее всего даётся, когда ты говоришь по-английски?", "What do you find...? спрашивает о личном впечатлении или трудности."),
        ("Интересы", "I enjoy making videos because it allows me to be creative and learn new skills.", "Мне нравится создавать видео, потому что это позволяет мне проявлять творчество и осваивать новые навыки.", "Enjoy употребляется с -ing; because вводит причину; allow someone to do — позволять кому-то делать.", "What kind of videos do you enjoy making, and why?", "Какие видео тебе нравится создавать и почему?", "What kind of спрашивает о типе или виде чего-либо."),
        ("Характер", "I try to stay calm when something goes wrong, because getting angry rarely solves the problem.", "Я стараюсь сохранять спокойствие, когда что-то идёт не так, потому что злость редко решает проблему.", "When вводит ситуацию; because объясняет причину; getting angry — форма -ing как название действия.", "How do you usually react when you face a difficult situation?", "Как ты обычно реагируешь, когда сталкиваешься с трудной ситуацией?", "Present Simple подходит для обычной реакции или привычки."),
        ("Планы и цели", "I am learning English because I would like to find better work opportunities abroad in the future.", "Я учу английский, потому что в будущем хотел бы найти лучшие возможности для работы за границей.", "Present Continuous описывает текущий процесс; would like to выражает желание; in the future указывает на будущее.", "What would you like to achieve in the next few years?", "Чего ты хотел бы достичь в ближайшие несколько лет?", "Would like to задаёт вежливый вопрос о целях и желаниях.")
    ],
    "На работе": [
        ("Общение с коллегами", "I usually discuss important tasks with my colleagues before we decide how to organise the work.", "Обычно я обсуждаю важные задачи с коллегами, прежде чем мы решаем, как организовать работу.", "Before вводит действие, которое происходит раньше; decide how to показывает косвенный вопрос.", "How do you deal with disagreements between colleagues?", "Как ты справляешься с разногласиями между коллегами?", "How do you deal with...? спрашивает о способе решения проблемы."),
        ("Разговор с начальником", "If I do not understand an instruction, I ask my manager to explain it rather than guess.", "Если я не понимаю указание, я прошу руководителя объяснить его, вместо того чтобы догадываться.", "First Conditional здесь не нужен: if описывает обычную ситуацию; rather than означает «вместо того чтобы».", "How would you explain a problem to your manager?", "Как бы ты объяснил проблему своему руководителю?", "Would + глагол используется для гипотетической или вежливой ситуации."),
        ("Рабочие задания", "I check my work carefully before I send it, because small mistakes can cause bigger problems later.", "Я внимательно проверяю свою работу перед отправкой, потому что небольшие ошибки могут позже вызвать более серьёзные проблемы.", "Before + Present Simple задаёт порядок действий; can cause выражает возможный результат.", "What do you do when a task is more difficult than you expected?", "Что ты делаешь, когда задание оказывается сложнее, чем ты ожидал?", "Than you expected — сравнение с ожиданием в прошлом."),
        ("График и смены", "I prefer a regular schedule because it helps me plan my family time and other responsibilities.", "Я предпочитаю постоянный график, потому что он помогает планировать время с семьёй и другие обязанности.", "Prefer выражает предпочтение; help + object + verb — помогать кому-то что-то делать.", "Would you rather work fixed hours or have a flexible schedule?", "Ты бы предпочёл работать по фиксированному графику или иметь гибкое расписание?", "Would rather выражает выбор между вариантами."),
        ("Проблемы на работе", "When a problem occurs, I try to find the cause first instead of blaming someone immediately.", "Когда возникает проблема, я стараюсь сначала найти причину, а не сразу обвинять кого-то.", "When вводит обычную ситуацию; instead of + -ing означает «вместо того чтобы».", "Can you describe a problem you solved at work?", "Можешь описать проблему, которую ты решил на работе?", "Past Simple в придаточной части описывает завершённый случай.")
    ],
    "Поиск работы": [
        ("Поиск вакансии", "I compare several job offers before I apply, because the duties and conditions can be very different.", "Перед откликом я сравниваю несколько предложений о работе, потому что обязанности и условия могут сильно отличаться.", "Before + Present Simple показывает порядок действий; because вводит причину.", "What do you look for when you compare job offers?", "На что ты обращаешь внимание, когда сравниваешь предложения о работе?", "What do you look for спрашивает о критериях выбора."),
        ("Условия работы", "I am willing to learn new tasks, provided that the working conditions are safe and clearly explained.", "Я готов осваивать новые задачи при условии, что условия труда безопасны и чётко объяснены.", "Be willing to означает «быть готовым»; provided that означает «при условии, что».", "Which working conditions are most important to you?", "Какие условия работы для тебя наиболее важны?", "Which помогает выбрать из нескольких возможных условий."),
        ("Зарплата", "A good salary is important, but I also consider the working hours and opportunities for development.", "Хорошая зарплата важна, но я также учитываю рабочие часы и возможности для развития.", "But соединяет противоположные мысли; also добавляет ещё один важный фактор.", "What matters more to you: salary or free time?", "Что для тебя важнее: зарплата или свободное время?", "What matters more просит сравнить важность двух вещей."),
        ("График", "I would prefer a schedule that gives me enough time to rest and take care of my family.", "Я бы предпочёл график, который оставляет мне достаточно времени для отдыха и заботы о семье.", "Would prefer выражает предпочтение; that связывает слово schedule с пояснением.", "Would you accept night shifts if the salary were higher?", "Согласился бы ты на ночные смены, если бы зарплата была выше?", "Second Conditional описывает воображаемую ситуацию."),
        ("Отклик на вакансию", "I contacted the company to ask whether the position was still available and what experience they required.", "Я связался с компанией, чтобы узнать, открыта ли ещё вакансия и какой опыт им требуется.", "Past Simple описывает завершённое действие; whether вводит косвенный вопрос «ли...».", "What information would you include in an application?", "Какую информацию ты бы указал в заявке?", "Would include используется для воображаемого или общего совета.")
    ],
    "Собеседование": [
        ("Знакомство", "Thank you for inviting me to the interview; I am pleased to have the opportunity to discuss the position.", "Спасибо, что пригласили меня на собеседование; я рад возможности обсудить эту должность.", "Thank you for + -ing благодарит за действие; opportunity to discuss — возможность обсудить.", "Could you briefly introduce yourself?", "Не могли бы вы кратко рассказать о себе?", "Could you — вежливая просьба; introduce yourself — представиться."),
        ("Рассказ о себе", "I have experience in driving and customer service, and I am interested in developing new professional skills.", "У меня есть опыт вождения и обслуживания клиентов, и я заинтересован в развитии новых профессиональных навыков.", "Have experience in + существительное/-ing; interested in + -ing.", "Why are you interested in this position?", "Почему вас заинтересовала эта должность?", "Present Simple спрашивает о причине нынешнего интереса."),
        ("Опыт работы", "In my previous job, I had to deal with different customers, which helped me become more patient.", "На предыдущей работе мне приходилось общаться с разными клиентами, что помогло мне стать терпеливее.", "Had to выражает необходимость в прошлом; which относится ко всей предыдущей мысли.", "Can you give an example of a difficult situation at work?", "Можете привести пример трудной ситуации на работе?", "Can you give an example просит подтвердить навык конкретным случаем."),
        ("Навыки", "One of my strengths is that I learn quickly, especially when I can practise a new skill regularly.", "Одна из моих сильных сторон — я быстро учусь, особенно когда могу регулярно практиковать новый навык.", "One of my strengths — конструкция для описания сильных сторон; especially выделяет условие.", "Which of your skills would be most useful in this job?", "Какие из ваших навыков были бы наиболее полезны на этой работе?", "Would be — условная форма для оценки возможной пользы."),
        ("Вопросы работодателю", "Before accepting an offer, I would like to understand the responsibilities and the usual working schedule.", "Перед принятием предложения я хотел бы понять обязанности и обычный рабочий график.", "Before + -ing обозначает действие до другого; would like to — вежливое желание.", "Could you tell me what a typical working day looks like?", "Не могли бы вы рассказать, как обычно проходит рабочий день?", "Косвенный вопрос what a typical day looks like сохраняет прямой порядок слов.")
    ],
    "В магазине": [
        ("Поиск товара", "I have checked a few shops, but I have not found the model I need yet.", "Я проверил несколько магазинов, но пока не нашёл нужную мне модель.", "Present Perfect описывает поиск и результат, актуальные сейчас; yet часто используется в отрицаниях.", "Have you got anything similar but less expensive?", "У вас есть что-нибудь похожее, но дешевле?", "Anything similar — что-нибудь похожее; less expensive — менее дорогое."),
        ("Цена и оплата", "Although the price is reasonable, I would like to compare it with a few other offers first.", "Хотя цена разумная, я хотел бы сначала сравнить её с несколькими другими предложениями.", "Although вводит противопоставление; would like to выражает вежливое намерение.", "Is there any discount if I buy two of them?", "Есть ли скидка, если я куплю две штуки?", "First Conditional в вопросе о возможном условии покупки."),
        ("Размер и цвет", "The jacket fits well, but I am not sure whether this colour suits me.", "Куртка хорошо сидит, но я не уверен, подходит ли мне этот цвет.", "Fits и suits — глаголы в Present Simple; whether вводит косвенный вопрос.", "Do you think this size is right for me?", "Как ты думаешь, этот размер мне подходит?", "Do you think вводит мнение; далее идёт обычный порядок слов."),
        ("Возврат товара", "I bought this item last week, but it stopped working after only two days.", "Я купил этот товар на прошлой неделе, но он перестал работать всего через два дня.", "Past Simple описывает завершённые события в прошлом; stop + -ing.", "Could I return it or exchange it for another one?", "Могу ли я вернуть его или обменять на другой?", "Could I — вежливый вопрос о возможности.")
    ],
    "На улице": [
        ("Как найти дорогу", "I was walking in the wrong direction until someone showed me the correct way.", "Я шёл не в ту сторону, пока кто-то не показал мне правильную дорогу.", "Past Continuous показывает длительное действие, прерванное другим событием; until — до тех пор пока.", "Could you explain how I can get to the city centre?", "Не могли бы вы объяснить, как добраться до центра города?", "Косвенный вопрос how I can get сохраняет прямой порядок слов."),
        ("Вопрос прохожему", "I usually check the route on my phone, but sometimes it is easier to ask a local person.", "Обычно я проверяю маршрут на телефоне, но иногда проще спросить местного жителя.", "Present Simple описывает привычку; sometimes обозначает периодичность.", "Do you know if this bus stops near the railway station?", "Вы не знаете, останавливается ли этот автобус возле вокзала?", "Do you know if вводит косвенный вопрос с прямым порядком слов."),
        ("Ориентиры", "The building is opposite the bank, so you should be able to recognise it easily.", "Здание находится напротив банка, поэтому ты должен легко его узнать.", "Opposite обозначает расположение; should be able to выражает ожидаемую возможность.", "What landmarks should I look for on the way?", "Какие ориентиры мне искать по дороге?", "Should здесь спрашивает о полезном совете."),
        ("Помощь на улице", "I offered to help the tourist because he seemed confused and could not find his hotel.", "Я предложил помочь туристу, потому что он выглядел растерянным и не мог найти гостиницу.", "Past Simple описывает события; offer to help — предложить помощь; seemed — казался.", "What would you do if a visitor asked you for directions?", "Что бы ты сделал, если бы приезжий попросил тебя объяснить дорогу?", "Second Conditional задаёт воображаемую ситуацию.")
    ],
    "На транспорте": [
        ("Автобус и остановка", "The bus was already full when it arrived, so we decided to wait for the next one.", "Автобус уже был полон, когда приехал, поэтому мы решили подождать следующий.", "Past Perfect здесь не обязателен: Past Simple с already описывает состояние к моменту события; so показывает результат.", "What do you do if the bus is late?", "Что ты делаешь, если автобус опаздывает?", "Present Simple описывает обычную реакцию."),
        ("Покупка билета", "I booked my ticket online because it was cheaper than buying it at the station.", "Я купил билет онлайн, потому что это было дешевле, чем покупать его на вокзале.", "Past Simple описывает завершённую покупку; cheaper than — сравнительная конструкция.", "Would you rather buy a ticket online or at the station?", "Ты бы предпочёл купить билет онлайн или на вокзале?", "Would rather помогает сравнить предпочтения."),
        ("Маршрут", "We changed trains in the city centre, which made the journey a little longer.", "Мы пересели на другой поезд в центре города, из-за чего поездка стала немного дольше.", "Past Simple описывает поездку; which добавляет результат предыдущего действия.", "How do you usually plan a long journey?", "Как ты обычно планируешь долгую поездку?", "Present Simple используется для привычного способа действий."),
        ("Поезд и метро", "If we miss this train, we will have to wait another thirty minutes.", "Если мы опоздаем на этот поезд, нам придётся ждать ещё тридцать минут.", "First Conditional: после if — Present Simple, в главной части — will.", "What would you do if you missed your last train?", "Что бы ты сделал, если бы опоздал на последний поезд?", "Second Conditional описывает воображаемую ситуацию.")
    ],
    "С другом": [
        ("Планы", "We have not decided where to go yet, but we are thinking about visiting a new place.", "Мы ещё не решили, куда пойти, но думаем посетить новое место.", "Present Perfect с yet описывает отсутствие решения до сих пор; think about + -ing.", "What would you suggest doing this weekend?", "Что бы ты предложил сделать в эти выходные?", "Would suggest + -ing используется для предложения идеи."),
        ("Повседневный разговор", "I have been quite busy recently, so I have not had much time to meet my friends.", "В последнее время я был довольно занят, поэтому у меня было мало времени встречаться с друзьями.", "Present Perfect с recently связывает недавний период с настоящим; have time to do — иметь время сделать.", "What have you been busy with recently?", "Чем ты был занят в последнее время?", "Present Perfect Continuous спрашивает о недавней деятельности."),
        ("Приглашение", "I would love to come, but I have already arranged something with my family.", "Я с удовольствием пришёл бы, но я уже кое-что запланировал с семьёй.", "Would love to — дружелюбное согласие; have arranged — уже договорился / запланировал.", "Would you like to join us for dinner on Saturday?", "Ты хотел бы присоединиться к нам на ужин в субботу?", "Would you like to — вежливое приглашение."),
        ("Совместные дела", "We could save money if we shared the cost instead of paying for everything separately.", "Мы могли бы сэкономить, если бы разделили расходы вместо того, чтобы каждый платил отдельно.", "Could выражает возможный вариант; if + Past Simple / could — Second Conditional.", "How could we organise this more cheaply?", "Как мы могли бы организовать это дешевле?", "Could задаёт вопрос о возможном решении.")
    ],
    "В ресторане": [
        ("Заказ еды", "I would like to try the local dish because I have never tasted it before.", "Я хотел бы попробовать местное блюдо, потому что раньше никогда его не пробовал.", "Would like to — вежливое желание; Present Perfect с never описывает жизненный опыт.", "Could you recommend something that is not too spicy?", "Не могли бы вы порекомендовать что-нибудь не слишком острое?", "Could you — вежливая просьба; that связывает рекомендацию с описанием."),
        ("Напитки", "I usually order water, although I sometimes choose fresh juice when it is available.", "Обычно я заказываю воду, хотя иногда выбираю свежий сок, если он есть.", "Present Simple описывает привычки; although вводит противопоставление.", "Do you have any freshly squeezed juice?", "У вас есть свежевыжатый сок?", "Do you have — вопрос о наличии."),
        ("Просьба к официанту", "We have been waiting for our order for quite a while, so could you check it for us?", "Мы довольно долго ждём наш заказ, поэтому не могли бы вы проверить его для нас?", "Present Perfect Continuous показывает действие, которое длится до сих пор; could you — вежливая просьба.", "Could we have the bill when you have a moment?", "Не могли бы вы принести счёт, когда у вас будет минутка?", "When you have a moment — вежливое обозначение подходящего времени."),
        ("Оплата счёта", "The service was good, so I do not mind leaving a small tip.", "Обслуживание было хорошим, поэтому я не против оставить небольшие чаевые.", "Past Simple описывает обслуживание; do not mind + -ing означает «не возражать».", "Would it be possible to pay separately?", "Можно ли было бы заплатить отдельно?", "Would it be possible to — вежливая просьба о возможности.")
    ],
    "На прогулке": [
        ("Планы на прогулку", "If the weather stays warm, we will probably spend the afternoon outside.", "Если погода останется тёплой, мы, вероятно, проведём вторую половину дня на улице.", "First Conditional: if + Present Simple, will + глагол.", "What would you like to do if the weather is good?", "Что бы ты хотел сделать, если погода будет хорошей?", "Would like to спрашивает о желании в возможной ситуации."),
        ("Погода", "It had been raining all morning, but the weather finally improved in the afternoon.", "Всё утро шёл дождь, но после обеда погода наконец улучшилась.", "Past Perfect Continuous подчёркивает длительность до момента в прошлом; finally показывает итог.", "How does the weather affect your plans?", "Как погода влияет на твои планы?", "Present Simple спрашивает об обычном влиянии."),
        ("Парк и город", "The park has become more popular since the city added new paths and playgrounds.", "Парк стал популярнее с тех пор, как город добавил новые дорожки и игровые площадки.", "Present Perfect описывает изменение; since вводит момент начала периода.", "What could make your town a better place to live?", "Что могло бы сделать твой город лучше для жизни?", "Could make спрашивает о возможном улучшении."),
        ("Встреча", "I arrived a little late because the traffic was heavier than I had expected.", "Я приехал немного позже, потому что движение было интенсивнее, чем я ожидал.", "Past Simple описывает прибытие; Past Perfect показывает более раннее ожидание.", "What do you usually do when someone is late?", "Что ты обычно делаешь, когда кто-то опаздывает?", "Present Simple описывает обычную реакцию.")
    ],
    "Знакомство": [
        ("Первое знакомство", "I have recently moved to this area, so I am still getting to know the neighbourhood.", "Я недавно переехал в этот район, поэтому всё ещё знакомлюсь с окрестностями.", "Present Perfect с recently; get to know означает «постепенно узнавать / знакомиться».", "Have you lived here for a long time?", "Ты давно здесь живёшь?", "Present Perfect с for спрашивает о длительности периода до настоящего момента."),
        ("Имя и страна", "I come from Uzbekistan, but I would like to learn more about other countries and cultures.", "Я родом из Узбекистана, но хотел бы больше узнать о других странах и культурах.", "Come from описывает происхождение; would like to выражает желание.", "What do you like about your country?", "Что тебе нравится в твоей стране?", "Present Simple спрашивает о постоянном мнении."),
        ("Работа и интересы", "I work as a driver, and in my free time I enjoy creating videos and learning English.", "Я работаю водителем, а в свободное время люблю создавать видео и учить английский.", "Present Simple описывает работу; enjoy + -ing — увлечения.", "What do you enjoy doing outside work?", "Чем тебе нравится заниматься вне работы?", "Enjoy + -ing используется для интересов."),
        ("Вежливые вопросы", "I do not want to ask anything too personal, but I would be interested to hear about your work.", "Я не хочу спрашивать о чём-то слишком личном, но мне было бы интересно узнать о вашей работе.", "Would be interested to — вежливо выражает интерес; but показывает контраст.", "Would you mind telling me a little about your job?", "Не могли бы вы немного рассказать о своей работе?", "Would you mind + -ing — вежливая просьба.")
    ],
    "В аэропорту": [
        ("Регистрация", "We arrived early because we wanted to check in our luggage without rushing.", "Мы приехали заранее, потому что хотели сдать багаж без спешки.", "Past Simple описывает завершённые действия; without + -ing означает «без выполнения действия».", "Do you know where we should leave our bags?", "Вы знаете, где нам следует оставить сумки?", "Косвенный вопрос where we should leave сохраняет прямой порядок слов."),
        ("Паспортный контроль", "The officer asked me how long I planned to stay in the country.", "Сотрудник спросил меня, как долго я планировал оставаться в стране.", "Reported question: в косвенном вопросе порядок слов прямой; asked — прошедшее время.", "Could you tell me what documents I need to show?", "Не могли бы вы сказать, какие документы мне нужно показать?", "Косвенный вопрос what documents I need сохраняет прямой порядок слов."),
        ("Посадка", "Our flight was delayed, so the airline offered passengers a free drink.", "Наш рейс задержали, поэтому авиакомпания предложила пассажирам бесплатный напиток.", "Past Simple описывает завершённые события; so показывает результат.", "Has the boarding time changed?", "Время посадки изменилось?", "Present Perfect спрашивает об изменении, актуальном сейчас."),
        ("Багаж", "My suitcase did not arrive with the other bags, so I reported it to the airline desk.", "Мой чемодан не прибыл вместе с остальным багажом, поэтому я сообщил об этом на стойке авиакомпании.", "Past Simple описывает случившееся; report something to someone — сообщить о чём-то.", "What should I do if my luggage is missing?", "Что мне делать, если мой багаж пропал?", "Should используется для запроса совета.")
    ],
    "В гостинице": [
        ("Заселение", "Although I had booked a room online, the receptionist could not find my reservation at first.", "Хотя я забронировал номер онлайн, администратор сначала не смог найти моё бронирование.", "Past Perfect показывает более раннее бронирование; although вводит противопоставление.", "Could you check the reservation under my name again?", "Не могли бы вы ещё раз проверить бронирование на моё имя?", "Could you — вежливая просьба; under my name — на моё имя."),
        ("Бронирование", "I chose this hotel because it was close to the station and included breakfast.", "Я выбрал эту гостиницу, потому что она находилась рядом с вокзалом и включала завтрак.", "Past Simple описывает выбор и причины в прошлом; included согласуется с it.", "Is it possible to change my booking dates?", "Можно ли изменить даты моего бронирования?", "Is it possible to — вежливый вопрос о возможности."),
        ("Услуги гостиницы", "The room is comfortable, but the Wi-Fi connection is not as reliable as I expected.", "Номер удобный, но Wi-Fi работает не так надёжно, как я ожидал.", "Not as...as — сравнение; expected относится к ожиданию в прошлом.", "Could you tell me whether the hotel has a laundry service?", "Не могли бы вы сказать, есть ли в гостинице прачечная?", "Whether вводит косвенный вопрос «ли...»."),
        ("Выезд", "We need to check out before noon, although our train does not leave until the evening.", "Нам нужно выехать до полудня, хотя наш поезд отправляется только вечером.", "Need to выражает необходимость; although вводит противопоставление.", "Would it be possible to leave our bags here after check-out?", "Можно ли оставить здесь наши сумки после выезда?", "Would it be possible to — вежливая просьба.")
    ],
    "С семьёй": [
        ("Дома", "We share the household tasks because it is easier when everyone helps a little.", "Мы делим домашние обязанности, потому что так проще, когда каждый немного помогает.", "Share tasks означает «делить обязанности»; when вводит условие или ситуацию.", "How do you divide household tasks in your family?", "Как вы распределяете домашние обязанности в семье?", "Present Simple спрашивает об обычном порядке."),
        ("С детьми", "I try to help my children with their studies, but I also encourage them to solve problems on their own.", "Я стараюсь помогать детям с учёбой, но также поощряю их самостоятельно решать задачи.", "Try to и encourage someone to do — устойчивые конструкции; on their own — самостоятельно.", "What do you think children learn from doing things independently?", "Как ты думаешь, чему дети учатся, когда делают что-то самостоятельно?", "What do you think вводит вопрос о мнении."),
        ("Семейные планы", "We are thinking about taking a short trip because the children would enjoy seeing somewhere new.", "Мы думаем о короткой поездке, потому что детям понравилось бы увидеть новое место.", "Think about + -ing; would enjoy выражает предполагаемое удовольствие.", "Where would your family like to go on holiday?", "Куда твоя семья хотела бы поехать на отдых?", "Would like to спрашивает о предпочтении."),
        ("Домашние дела", "I usually do the shopping at the weekend so that we have everything we need during the week.", "Обычно я покупаю продукты по выходным, чтобы в течение недели у нас было всё необходимое.", "So that вводит цель; Present Simple описывает привычку.", "Which household task do you find the most tiring?", "Какую домашнюю обязанность ты считаешь самой утомительной?", "Find something + adjective — считать что-либо каким-либо.")
    ],
    "У врача": [
        ("Запись на приём", "I made an appointment because the pain had not disappeared after a few days.", "Я записался на приём, потому что боль не прошла через несколько дней.", "Past Perfect показывает состояние, продолжавшееся до записи; after задаёт последовательность.", "Could I make an appointment for later this week?", "Могу ли я записаться на приём на более позднее время на этой неделе?", "Could I — вежливый запрос возможности."),
        ("Описание самочувствия", "I have been feeling tired recently, especially after I finish work.", "В последнее время я чувствую усталость, особенно после окончания работы.", "Present Perfect Continuous описывает состояние или действие, продолжающееся в последнее время.", "How long have you been feeling this way?", "Как давно вы так себя чувствуете?", "Present Perfect Continuous спрашивает о длительности состояния."),
        ("Вопросы врача", "The doctor explained that I should get more rest and avoid heavy exercise for a while.", "Врач объяснил, что мне следует больше отдыхать и некоторое время избегать тяжёлых нагрузок.", "Reported speech: explained that; should + начальная форма глагола.", "Could you explain how often I should take this medicine?", "Не могли бы вы объяснить, как часто мне следует принимать это лекарство?", "Косвенный вопрос how often I should сохраняет прямой порядок слов."),
        ("Аптека", "The pharmacist offered me a cheaper alternative, but I wanted to check with my doctor first.", "Фармацевт предложил мне более дешёвую альтернативу, но сначала я хотел посоветоваться с врачом.", "Past Simple описывает разговор; cheaper — сравнительная степень.", "Is there a similar medicine that costs less?", "Есть ли похожее лекарство, которое стоит дешевле?", "That costs less — придаточная часть, описывающая medicine.")
    ],
    "По телефону": [
        ("Позвонить человеку", "I called the office twice, but nobody answered, so I decided to try again later.", "Я дважды позвонил в офис, но никто не ответил, поэтому решил попробовать позже.", "Past Simple описывает последовательность событий; so показывает результат.", "Could you put me through to the manager, please?", "Не могли бы вы соединить меня с руководителем?", "Put someone through — соединить по телефону; could — вежливая просьба."),
        ("Оставить сообщение", "I am calling to let you know that I will not be able to attend the meeting tomorrow.", "Я звоню, чтобы сообщить, что завтра не смогу присутствовать на встрече.", "Be able to выражает возможность; let you know — сообщить.", "Would you mind taking a message for him?", "Не могли бы вы передать ему сообщение?", "Would you mind + -ing — вежливая просьба."),
        ("Попросить повторить", "I did not catch the last part because the connection was breaking up.", "Я не расслышал последнюю часть, потому что связь прерывалась.", "Past Simple описывает ситуацию; break up — прерываться о связи.", "Could you repeat the last part a little more slowly?", "Не могли бы вы повторить последнюю часть немного медленнее?", "Could you — вежливая просьба."),
        ("Рабочий звонок", "I will send you the details by email as soon as I have checked the information.", "Я отправлю вам подробности по электронной почте, как только проверю информацию.", "Future Simple в главной части; после as soon as для будущего используется Present Simple.", "When would be a convenient time to call you back?", "Когда вам было бы удобно, чтобы я перезвонил?", "Would be — вежливое условное выражение.")
    ],
    "На стройке": [
        ("Инструменты", "We could finish the job faster if we had the right tools and enough space to work.", "Мы могли бы закончить работу быстрее, если бы у нас были подходящие инструменты и достаточно места.", "Second Conditional: if + Past Simple, could/would + глагол.", "Which tools would you need to complete this task safely?", "Какие инструменты понадобились бы тебе, чтобы безопасно выполнить эту задачу?", "Would need выражает предполагаемую потребность."),
        ("Задания", "Before we start, we should agree on who is responsible for each part of the job.", "Перед началом нам следует договориться, кто отвечает за каждую часть работы.", "Before + Present Simple; be responsible for — отвечать за.", "Could you explain which part I should do first?", "Не могли бы вы объяснить, какую часть мне следует сделать сначала?", "Косвенный вопрос which part I should сохраняет прямой порядок слов."),
        ("Безопасность", "Although the equipment looks safe, we must check it before using it.", "Хотя оборудование выглядит безопасным, мы должны проверить его перед использованием.", "Although вводит противопоставление; before using — перед тем как использовать.", "What should you do if you notice a safety problem?", "Что следует сделать, если ты заметишь проблему с безопасностью?", "Should спрашивает о правильном действии; if задаёт условие."),
        ("Общение с бригадой", "I prefer to discuss the plan with the team so that everyone understands their responsibilities.", "Я предпочитаю обсудить план с командой, чтобы каждый понимал свои обязанности.", "Prefer to do; so that вводит цель.", "How would you explain a change of plan to your team?", "Как бы ты объяснил своей команде изменение плана?", "Would explain используется для гипотетической ситуации.")
    ],
    "Покупка одежды": [
        ("Размер", "The trousers were too long, so I asked whether they could be shortened.", "Брюки оказались слишком длинными, поэтому я спросил, можно ли их укоротить.", "Past Simple описывает событие; косвенный вопрос whether they could — прямой порядок слов.", "Do you have the same trousers in a smaller size?", "У вас есть такие же брюки меньшего размера?", "Comparative smaller сравнивает размеры."),
        ("Цвет", "I usually choose darker colours because they are easier to match with other clothes.", "Обычно я выбираю более тёмные цвета, потому что их легче сочетать с другой одеждой.", "Present Simple описывает предпочтение; easier to match — сравнительная конструкция.", "Which colour do you think would suit me best?", "Какой цвет, по-твоему, подошёл бы мне лучше всего?", "Would suit выражает предполагаемый результат."),
        ("Примерка", "I tried on the jacket, but it was not comfortable when I moved my arms.", "Я примерил куртку, но в ней было неудобно, когда я двигал руками.", "Past Simple описывает примерку; when вводит момент или ситуацию.", "Could I try a different size?", "Можно мне примерить другой размер?", "Could I — вежливая просьба."),
        ("Оплата и возврат", "I kept the receipt in case I needed to return the shoes later.", "Я сохранил чек на случай, если мне понадобится позже вернуть обувь.", "In case означает «на случай если»; needed — Past Simple после kept.", "What is your policy on returning items?", "Какие у вас правила возврата товаров?", "What is your policy on — вопрос о правилах.")
    ],
    "Учёба": [
        ("Урок", "I understand the rule better when the teacher gives us examples from everyday life.", "Я лучше понимаю правило, когда учитель приводит нам примеры из повседневной жизни.", "Present Simple описывает то, что обычно помогает; when вводит условие.", "What helps you remember new English words?", "Что помогает тебе запоминать новые английские слова?", "Help + object + verb: helps you remember."),
        ("Домашнее задание", "I had difficulty with the exercise at first, but the examples helped me understand it.", "Сначала мне было трудно с упражнением, но примеры помогли мне его понять.", "Had difficulty with — испытывать трудности; help + object + verb.", "Which part of the homework did you find most difficult?", "Какая часть домашнего задания показалась тебе самой трудной?", "Past Simple спрашивает о конкретном задании."),
        ("Вопрос учителю", "I have read the instructions, but I am still not sure what I am expected to do.", "Я прочитал инструкции, но всё ещё не уверен, что именно от меня требуется.", "Present Perfect показывает прочитанное с результатом сейчас; be expected to — ожидаться, что кто-то сделает.", "Could you give me another example to make it clearer?", "Не могли бы вы привести ещё один пример, чтобы сделать это понятнее?", "Could you — вежливая просьба; to make — цель."),
        ("Экзамен", "I was nervous before the exam, although I felt more confident after I answered the first few questions.", "Перед экзаменом я нервничал, хотя почувствовал себя увереннее после того, как ответил на первые несколько вопросов.", "Past Simple описывает последовательность; although показывает контраст.", "How do you prepare when you have an important exam?", "Как ты готовишься, когда у тебя важный экзамен?", "Present Simple спрашивает о привычном способе подготовки.")
    ],
    "В банке": [
        ("Открытие счёта", "I would like to open an account, but I need to know which documents are required.", "Я хотел бы открыть счёт, но мне нужно знать, какие документы требуются.", "Would like to — вежливое желание; косвенный вопрос which documents are required.", "Could you explain what fees I would have to pay?", "Не могли бы вы объяснить, какие комиссии мне пришлось бы платить?", "Would have to выражает предполагаемую обязанность."),
        ("Карта", "My bank card stopped working yesterday, so I need to find out what happened.", "Моя банковская карта перестала работать вчера, поэтому мне нужно выяснить, что произошло.", "Past Simple описывает событие; find out what happened — выяснить, что случилось.", "Could you check whether my card has been blocked?", "Не могли бы вы проверить, не заблокировали ли мою карту?", "Whether вводит косвенный вопрос; Present Perfect описывает текущее состояние."),
        ("Перевод денег", "I checked the details twice before sending the money because I did not want to make a mistake.", "Я дважды проверил данные перед отправкой денег, потому что не хотел допустить ошибку.", "Before + -ing; Past Simple описывает завершённые действия.", "How long does an international transfer usually take?", "Сколько обычно занимает международный перевод?", "Present Simple спрашивает о типичном сроке."),
        ("Вопрос сотруднику", "The employee explained the process clearly, but I asked for written instructions as well.", "Сотрудник ясно объяснил процесс, но я также попросил письменные инструкции.", "Past Simple описывает разговор; as well означает «также».", "Would you mind explaining that charge on my statement?", "Не могли бы вы объяснить это списание в моей выписке?", "Would you mind + -ing — вежливая просьба.")
    ],
    "Поиск квартиры": [
        ("Просмотр квартиры", "Before I agree to rent a flat, I always ask to see it in person and check the condition of the rooms.", "Прежде чем согласиться арендовать квартиру, я всегда прошу посмотреть её лично и проверить состояние комнат.", "Before вводит действие, которое происходит раньше; agree to do означает «согласиться сделать»; in person — лично.", "What would you check during a viewing?", "Что бы ты проверил во время просмотра квартиры?", "Would + глагол помогает говорить о возможных действиях в такой ситуации."),
        ("Цена аренды", "I compare the monthly rent with my budget because I need to make sure that I can afford it every month.", "Я сравниваю ежемесячную аренду со своим бюджетом, потому что мне нужно убедиться, что я могу платить эту сумму каждый месяц.", "Compare A with B — сравнивать одно с другим; make sure — убедиться; afford — иметь финансовую возможность.", "How much of your monthly income would you spend on rent?", "Какую часть ежемесячного дохода ты бы тратил на аренду?", "Would spend задаёт гипотетический вопрос о возможном решении."),
        ("Условия", "I would ask whether utilities are included, how long the contract lasts, and who is responsible for repairs.", "Я бы спросил, включены ли коммунальные услуги, как долго действует договор и кто отвечает за ремонт.", "Косвенные вопросы после ask строятся с обычным порядком слов; be responsible for означает «отвечать за».", "Which rental conditions would you clarify before moving in?", "Какие условия аренды ты бы уточнил перед переездом?", "Would clarify — гипотетическое действие; before moving in — до заселения."),
        ("Договор", "I would read the rental agreement carefully and ask for an explanation if any clause was unclear.", "Я бы внимательно прочитал договор аренды и попросил объяснение, если бы какой-либо пункт был непонятен.", "Would + глагол описывает предполагаемое действие; if вводит условие; any clause — любой пункт договора.", "What would you do if you disagreed with a clause in the contract?", "Что бы ты сделал, если бы не согласился с пунктом договора?", "Second Conditional: would + глагол в главной части и Past Simple после if.")
    ],
    "Поиск квартиры": [
        ("Просмотр квартиры", "The flat looked smaller than it did in the photos, but the location was very convenient.", "Квартира выглядела меньше, чем на фотографиях, но расположение было очень удобным.", "Past Simple описывает впечатление; smaller than — сравнение.", "Could we arrange another time to view the apartment?", "Можем ли мы договориться о другом времени просмотра квартиры?", "Could we — вежливое предложение."),
        ("Цена аренды", "The rent is slightly higher than I expected, especially because utilities are not included.", "Аренда немного выше, чем я ожидал, особенно потому, что коммунальные услуги не включены.", "Higher than — сравнение; because вводит причину.", "Would the landlord consider a lower monthly rent?", "Рассмотрел бы арендодатель более низкую ежемесячную плату?", "Would consider — вежливый вопрос о возможном решении."),
        ("Условия", "Before I make a decision, I need to know whether pets are allowed and who pays for repairs.", "Прежде чем принять решение, мне нужно узнать, разрешены ли домашние животные и кто оплачивает ремонт.", "Before + Present Simple; whether и who вводят косвенные вопросы.", "Are there any extra costs that are not mentioned in the advert?", "Есть ли дополнительные расходы, которые не указаны в объявлении?", "Придаточная часть that are not mentioned уточняет costs."),
        ("Договор", "I read the agreement carefully because I wanted to understand my responsibilities before signing it.", "Я внимательно прочитал договор, потому что хотел понять свои обязанности перед подписанием.", "Past Simple описывает действие; before signing — перед подписанием.", "Could I have a day to read the contract before I sign it?", "Можно мне один день, чтобы прочитать договор до подписания?", "Could I have — вежливая просьба; before + Present Simple.")
    ]
}

WORD_TRANSLATIONS = {
    "i":"я", "you":"ты / вы", "he":"он", "she":"она", "we":"мы", "they":"они",
    "my":"мой / моя / мои", "your":"твой / ваш", "his":"его", "her":"её", "our":"наш",
    "am":"форма «быть» с I", "is":"форма «быть» с he / she / it", "are":"форма «быть» с you / we / they",
    "a":"слово перед одним предметом; обычно отдельно не переводится", "an":"слово перед одним предметом; обычно отдельно не переводится",
    "the":"слово перед конкретным предметом; часто отдельно не переводится",
    "can":"могу / умею", "could":"мог бы / могли бы", "will":"буду; показатель будущего", "would":"бы; вежливая форма",
    "do":"вспомогательное слово для вопросов и отрицаний", "does":"вспомогательное слово для вопросов с he / she / it",
    "did":"вспомогательное слово для вопросов и отрицаний в прошлом", "not":"не", "to":"частица перед глаголом; также «к»", 
    "in":"в", "at":"в / у", "on":"на", "for":"для", "from":"из / от", "with":"с", "and":"и", "or":"или",
    "of":"из / о / принадлежность", "about":"о / об", "because":"потому что", "what":"что / какой", "where":"где / куда",
    "when":"когда", "why":"почему", "who":"кто", "how":"как", "which":"который / какой",
    "name":"имя", "old":"лет (в возрасте); старый", "years":"годы / лет", "year":"год", "live":"жить", "lives":"живёт",
    "from":"из", "people":"люди / человек", "family":"семья", "have":"иметь; у меня есть", "has":"имеет / у него есть",
    "children":"дети", "child":"ребёнок", "married":"женат / замужем", "eyes":"глаза", "eye":"глаз",
    "colour":"цвет", "color":"цвет", "hair":"волосы", "black":"чёрный", "brown":"коричневый / карий",
    "blue":"синий / голубой", "green":"зелёный", "grey":"серый", "gray":"серый", "hazel":"ореховый",
    "head":"голова", "nose":"нос", "mouth":"рот", "hand":"рука / кисть", "hands":"руки / кисти",
    "leg":"нога", "legs":"ноги", "feet":"ступни", "ears":"уши", "these":"эти", "are":"есть / являются",
    "drive":"водить машину", "driving":"вождение", "car":"машина", "cook":"готовить", "cooking":"приготовление еды",
    "use":"использовать / пользоваться", "computer":"компьютер", "make":"делать / создавать", "videos":"видео",
    "speak":"говорить", "speaks":"говорит", "language":"язык", "languages":"языки", "work":"работать / работа",
    "works":"работает", "job":"работа", "driver":"водитель", "teacher":"учитель", "builder":"строитель",
    "free":"свободный", "time":"время", "like":"нравиться / любить", "reading":"чтение", "walking":"прогулка",
    "watching":"просмотр", "films":"фильмы", "learning":"изучение / учёба", "want":"хотеть", "improve":"улучшать",
    "english":"английский язык", "good":"хороший / хорошо", "person":"человек", "tall":"высокий", "short":"невысокий / короткий",
    "average":"средний", "height":"рост", "there":"там; в конструкции there are — есть", "are":"форма «быть»",
    "many":"много / сколько", "much":"много / сколько", "some":"немного / несколько", "very":"очень",
    "please":"пожалуйста", "me":"меня / мне", "it":"это / его / её", "this":"это / этот", "that":"то / тот",
    "myself":"сам / себя", "as":"в качестве / как", "a":"неопределённый артикль", "full-time":"полный рабочий день",
    "part-time":"неполный рабочий день", "permanent":"постоянный", "looking":"ищу / ищущий", "look":"смотреть / искать",
    "look for":"искать", "experience":"опыт", "salary":"зарплата", "start":"начинать", "tomorrow":"завтра",
    "next":"следующий", "week":"неделя", "position":"должность", "available":"доступный / свободный",
    "apply":"подавать заявку", "shift":"смена", "time":"время", "help":"помощь / помогать", "task":"задание",
    "finished":"закончил", "show":"показывать", "tell":"говорить / рассказывать", "should":"следует / нужно",
    "manager":"руководитель", "colleague":"коллега", "team":"команда", "eight":"восемь", "nine":"девять",
    "seven":"семь", "today":"сегодня", "tonight":"сегодня вечером", "tomorrow":"завтра", "later":"позже",
    "meet":"встречаться", "call":"звонить", "coffee":"кофе", "walk":"гулять / идти пешком", "park":"парк",
    "sunny":"солнечный", "warm":"тёплый", "cloudy":"облачный", "bus":"автобус", "stop":"остановка",
    "station":"станция / вокзал", "bank":"банк", "hospital":"больница", "left":"лево / налево", "right":"право / направо",
    "straight":"прямо", "far":"далеко", "ticket":"билет", "airport":"аэропорт", "city":"город", "centre":"центр",
    "center":"центр", "menu":"меню", "bill":"счёт", "food":"еда", "water":"вода", "tea":"чай",
    "passport":"паспорт", "boarding":"посадка", "luggage":"багаж", "room":"комната / номер", "key":"ключ",
    "breakfast":"завтрак", "doctor":"врач", "headache":"головная боль", "feel":"чувствовать себя", "well":"хорошо",
    "problem":"проблема", "need":"нужно / нуждаться", "see":"видеть / обратиться к", "phone":"телефон",
    "shirt":"рубашка", "shoes":"обувь", "bag":"сумка", "larger":"больше", "size":"размер", "return":"возвращать",
    "item":"товар / предмет", "card":"карта", "pay":"платить", "account":"счёт", "money":"деньги",
    "transfer":"переводить", "cash":"наличные", "machine":"аппарат", "apartment":"квартира", "rent":"аренда",
    "bills":"счета / коммунальные платежи", "included":"включён", "house":"дом", "flat":"квартира"
}

WORD_IPA = {
    "i": "/aɪ/",
    "you": "/juː/",
    "he": "/hiː/",
    "she": "/ʃiː/",
    "we": "/wiː/",
    "they": "/ðeɪ/",
    "my": "/maɪ/",
    "your": "/jɔːr/",
    "am": "/æm/",
    "is": "/ɪz/",
    "are": "/ɑːr/",
    "a": "/ə/",
    "an": "/ən/",
    "the": "/ðə/",
    "and": "/ænd/",
    "or": "/ɔːr/",
    "but": "/bʌt/",
    "to": "/tuː/",
    "in": "/ɪn/",
    "at": "/æt/",
    "on": "/ɒn/",
    "for": "/fɔːr/",
    "from": "/frɒm/",
    "with": "/wɪð/",
    "of": "/əv/",
    "about": "/əˈbaʊt/",
    "because": "/bɪˈkɒz/",
    "please": "/pliːz/",
    "what": "/wɒt/",
    "where": "/weər/",
    "when": "/wen/",
    "why": "/waɪ/",
    "who": "/huː/",
    "how": "/haʊ/",
    "which": "/wɪtʃ/",
    "could": "/kʊd/",
    "can": "/kæn/",
    "would": "/wʊd/",
    "will": "/wɪl/",
    "do": "/duː/",
    "does": "/dʌz/",
    "did": "/dɪd/",
    "not": "/nɒt/",
    "have": "/hæv/",
    "has": "/hæz/",
    "name": "/neɪm/",
    "old": "/əʊld/",
    "years": "/jɪəz/",
    "year": "/jɪər/",
    "live": "/lɪv/",
    "people": "/ˈpiːpəl/",
    "family": "/ˈfæməli/",
    "children": "/ˈtʃɪldrən/",
    "child": "/tʃaɪld/",
    "married": "/ˈmærid/",
    "eyes": "/aɪz/",
    "eye": "/aɪ/",
    "colour": "/ˈkʌlər/",
    "color": "/ˈkʌlər/",
    "hair": "/heər/",
    "black": "/blæk/",
    "brown": "/braʊn/",
    "blue": "/bluː/",
    "green": "/ɡriːn/",
    "grey": "/ɡreɪ/",
    "gray": "/ɡreɪ/",
    "head": "/hed/",
    "nose": "/nəʊz/",
    "mouth": "/maʊθ/",
    "hand": "/hænd/",
    "hands": "/hændz/",
    "leg": "/leɡ/",
    "legs": "/leɡz/",
    "feet": "/fiːt/",
    "drive": "/draɪv/",
    "driving": "/ˈdraɪvɪŋ/",
    "car": "/kɑːr/",
    "cook": "/kʊk/",
    "cooking": "/ˈkʊkɪŋ/",
    "use": "/juːz/",
    "computer": "/kəmˈpjuːtər/",
    "make": "/meɪk/",
    "videos": "/ˈvɪdiəʊz/",
    "speak": "/spiːk/",
    "speaks": "/spiːks/",
    "language": "/ˈlæŋɡwɪdʒ/",
    "languages": "/ˈlæŋɡwɪdʒɪz/",
    "work": "/wɜːk/",
    "works": "/wɜːks/",
    "job": "/dʒɒb/",
    "driver": "/ˈdraɪvər/",
    "teacher": "/ˈtiːtʃər/",
    "builder": "/ˈbɪldər/",
    "free": "/friː/",
    "time": "/taɪm/",
    "like": "/laɪk/",
    "reading": "/ˈriːdɪŋ/",
    "walking": "/ˈwɔːkɪŋ/",
    "films": "/fɪlmz/",
    "learning": "/ˈlɜːnɪŋ/",
    "want": "/wɒnt/",
    "improve": "/ɪmˈpruːv/",
    "english": "/ˈɪŋɡlɪʃ/",
    "good": "/ɡʊd/",
    "person": "/ˈpɜːsən/",
    "tall": "/tɔːl/",
    "short": "/ʃɔːt/",
    "height": "/haɪt/",
    "many": "/ˈmeni/",
    "much": "/mʌtʃ/",
    "some": "/sʌm/",
    "very": "/ˈveri/",
    "me": "/miː/",
    "it": "/ɪt/",
    "this": "/ðɪs/",
    "that": "/ðæt/",
    "myself": "/maɪˈself/",
    "experience": "/ɪkˈspɪəriəns/",
    "salary": "/ˈsæləri/",
    "tomorrow": "/təˈmɒrəʊ/",
    "week": "/wiːk/",
    "position": "/pəˈzɪʃən/",
    "available": "/əˈveɪləbl/",
    "apply": "/əˈplaɪ/",
    "shift": "/ʃɪft/",
    "help": "/help/",
    "task": "/tɑːsk/",
    "finished": "/ˈfɪnɪʃt/",
    "show": "/ʃəʊ/",
    "tell": "/tel/",
    "manager": "/ˈmænɪdʒər/",
    "colleague": "/ˈkɒliːɡ/",
    "team": "/tiːm/",
    "today": "/təˈdeɪ/",
    "tonight": "/təˈnaɪt/",
    "later": "/ˈleɪtər/",
    "meet": "/miːt/",
    "call": "/kɔːl/",
    "coffee": "/ˈkɒfi/",
    "walk": "/wɔːk/",
    "park": "/pɑːk/",
    "sunny": "/ˈsʌni/",
    "warm": "/wɔːm/",
    "cloudy": "/ˈklaʊdi/",
    "bus": "/bʌs/",
    "stop": "/stɒp/",
    "station": "/ˈsteɪʃən/",
    "bank": "/bæŋk/",
    "hospital": "/ˈhɒspɪtl/",
    "left": "/left/",
    "right": "/raɪt/",
    "straight": "/streɪt/",
    "far": "/fɑːr/",
    "ticket": "/ˈtɪkɪt/",
    "airport": "/ˈeəpɔːt/",
    "city": "/ˈsɪti/",
    "centre": "/ˈsentər/",
    "center": "/ˈsentər/",
    "menu": "/ˈmenjuː/",
    "bill": "/bɪl/",
    "food": "/fuːd/",
    "water": "/ˈwɔːtər/",
    "tea": "/tiː/",
    "passport": "/ˈpɑːspɔːt/",
    "luggage": "/ˈlʌɡɪdʒ/",
    "room": "/ruːm/",
    "key": "/kiː/",
    "breakfast": "/ˈbrekfəst/",
    "doctor": "/ˈdɒktər/",
    "headache": "/ˈhedeɪk/",
    "feel": "/fiːl/",
    "well": "/wel/",
    "problem": "/ˈprɒbləm/",
    "need": "/niːd/",
    "phone": "/fəʊn/",
    "shirt": "/ʃɜːt/",
    "shoes": "/ʃuːz/",
    "bag": "/bæɡ/",
    "larger": "/ˈlɑːdʒər/",
    "size": "/saɪz/",
    "return": "/rɪˈtɜːn/",
    "item": "/ˈaɪtəm/",
    "card": "/kɑːd/",
    "pay": "/peɪ/",
    "account": "/əˈkaʊnt/",
    "money": "/ˈmʌni/",
    "transfer": "/trænsˈfɜːr/",
    "cash": "/kæʃ/",
    "machine": "/məˈʃiːn/",
    "apartment": "/əˈpɑːtmənt/",
    "rent": "/rent/",
    "bills": "/bɪlz/",
    "included": "/ɪnˈkluːdɪd/",
    "house": "/haʊs/",
    "flat": "/flæt/",
    "hello": "/həˈləʊ/",
    "hi": "/haɪ/",
    "nice": "/naɪs/",
    "ready": "/ˈredi/",
    "order": "/ˈɔːdə/",
    "chicken": "/ˈtʃɪkɪn/",
    "without": "/wɪˈðaʊt/",
    "onions": "/ˈʌnjənz/",
    "reservation": "/ˌrezəˈveɪʃən/",
    "appointment": "/əˈpɔɪntmənt/",
    "homework": "/ˈhəʊmwɜːk/",
    "exercise": "/ˈeksəsaɪz/",
    "question": "/ˈkwestʃən/",
    "answer": "/ˈɑːnsər/",
    "responsible": "/rɪˈspɒnsəbl/",
    "quickly": "/ˈkwɪkli/",
    "training": "/ˈtreɪnɪŋ/",
    "employees": "/ɪmˈplɔɪiːz/",
    "abroad": "/əˈbrɔːd/"
}

def _load_core_sentence_dictionary():
    """Read the main dictionary so exercise words use the same translations."""
    import json
    try:
        data = json.loads((Path(__file__).parent / "core_vocabulary.json").read_text(encoding="utf-8"))
        return {
            str(item.get("word", "")).casefold(): {
                "translation": str(item.get("translation", "")).strip(),
                "ipa": str(item.get("ipa", "")).strip(),
            }
            for item in data
            if item.get("word") and item.get("translation")
        }
    except Exception:
        return {}


_CORE_SENTENCE_DICTIONARY = _load_core_sentence_dictionary()

# Contextual meanings used in the sentence builder. These take priority over
# broad dictionary meanings when a word has a special grammatical function.
_SENTENCE_CONTEXT_TRANSLATIONS = {
    "that": "что — вводит дополнительную часть предложения",
    "to": "частица перед глаголом; want to find — хотеть найти",
    "a": "артикль перед одним предметом; отдельно обычно не переводится",
    "abroad": "за границей / за рубежом",
    "tell": "сказать / сообщить",
    "me": "мне",
    "good": "хороший; перед job — хорошую",
    "job": "работа / должность; здесь: работу",
}

_SENTENCE_PHRASES = [
    ("tell me that", "скажи мне, что"),
    ("want to find a good job abroad", "хотеть найти хорошую работу за границей"),
    ("find a good job abroad", "найти хорошую работу за границей"),
    ("want to find", "хотеть найти"),
    ("find a good job", "найти хорошую работу"),
    ("a good job abroad", "хорошую работу за границей"),
    ("a good job", "хорошую работу"),
    ("good job", "хорошая работа"),
    ("look for", "искать"),
    ("looking for", "искать"),
    ("would like to", "хотел бы"),
    ("work abroad", "работать за границей"),
]


def _sentence_word_base(key):
    irregular = {
        "found": "find", "said": "say", "told": "tell", "went": "go",
        "gone": "go", "made": "make", "had": "have", "was": "be",
        "were": "be", "got": "get", "gave": "give", "taken": "take",
        "written": "write", "written": "write", "bought": "buy",
    }
    if key in irregular:
        return irregular[key]
    candidates = []
    if len(key) > 5 and key.endswith("ies"):
        candidates.append(key[:-3] + "y")
    if len(key) > 5 and key.endswith("ing"):
        stem = key[:-3]
        candidates.extend([stem, stem + "e"])
        if len(stem) > 2 and stem[-1] == stem[-2]:
            candidates.append(stem[:-1])
    if len(key) > 4 and key.endswith("ied"):
        candidates.append(key[:-3] + "y")
    if len(key) > 4 and key.endswith("ed"):
        stem = key[:-2]
        candidates.extend([stem, stem + "e"])
        if len(stem) > 2 and stem[-1] == stem[-2]:
            candidates.append(stem[:-1])
    if len(key) > 4 and key.endswith("es"):
        candidates.append(key[:-2])
    if len(key) > 3 and key.endswith("s"):
        candidates.append(key[:-1])
    return next((candidate for candidate in candidates
                 if candidate in WORD_TRANSLATIONS or candidate in _CORE_SENTENCE_DICTIONARY), key)


def _current_sentence_vocabulary(sentence):
    """Return every unique word with a real translation from the course or core dictionary."""
    words = re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)?", sentence)
    result = []
    seen = set()
    for word in words:
        key = word.casefold().replace("’", "'")
        if key in seen:
            continue
        seen.add(key)
        base = _sentence_word_base(key)
        entry = _CORE_SENTENCE_DICTIONARY.get(key) or _CORE_SENTENCE_DICTIONARY.get(base, {})
        translation = (
            _SENTENCE_CONTEXT_TRANSLATIONS.get(key)
            or WORD_TRANSLATIONS.get(key)
            or WORD_TRANSLATIONS.get(base)
            or entry.get("translation")
        )
        if not translation:
            translation = "имя собственное" if word[:1].isupper() else "перевод уточняется"
        result.append((word, translation))
    return result


def _current_sentence_phrases(sentence):
    low = re.sub(r"[^a-z' ]", " ", sentence.casefold())
    low = " ".join(low.split())
    return [(phrase, meaning) for phrase, meaning in _SENTENCE_PHRASES
            if re.search(r"(?<![a-z])" + re.escape(phrase) + r"(?![a-z])", low)]


def _current_sentence_ipa(word):
    key = word.casefold().replace("’", "'")
    base = _sentence_word_base(key)
    return WORD_IPA.get(key) or WORD_IPA.get(base) or _CORE_SENTENCE_DICTIONARY.get(key, {}).get("ipa") or _CORE_SENTENCE_DICTIONARY.get(base, {}).get("ipa") or "транскрипция уточняется"

def ensure_tables():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS situation_trainer_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT, situation TEXT NOT NULL,
            subtopic TEXT NOT NULL, level TEXT NOT NULL, mode TEXT NOT NULL,
            prompt TEXT NOT NULL, expected TEXT NOT NULL, user_answer TEXT NOT NULL,
            is_correct INTEGER NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS situation_trainer_notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT, situation TEXT NOT NULL,
            subtopic TEXT NOT NULL, level TEXT NOT NULL, mode TEXT NOT NULL,
            prompt TEXT NOT NULL, expected TEXT NOT NULL, grammar TEXT DEFAULT '',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(situation, subtopic, level, mode, prompt, expected)
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS personal_sentence_favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            russian TEXT NOT NULL,
            english TEXT NOT NULL,
            grammar TEXT DEFAULT '',
            level TEXT NOT NULL DEFAULT 'A1',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(russian, english)
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS situation_trainer_review (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            situation TEXT NOT NULL, subtopic TEXT NOT NULL, level TEXT NOT NULL,
            mode TEXT NOT NULL, prompt TEXT NOT NULL, expected TEXT NOT NULL,
            due_date TEXT NOT NULL,
            interval_days INTEGER NOT NULL DEFAULT 1,
            repetitions INTEGER NOT NULL DEFAULT 0,
            last_answer TEXT DEFAULT '',
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(situation, subtopic, level, prompt, expected)
        )""")


def _schedule_situation_review(situation, subtopic, level, mode, prompt, expected, user_answer, is_correct):
    """Schedule missed exercises for spaced repetition at 1, 3, 7 and 14 days."""
    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute(
            """SELECT id, repetitions FROM situation_trainer_review
               WHERE situation=? AND subtopic=? AND level=? AND prompt=? AND expected=?""",
            (situation, subtopic, level, prompt, expected)
        ).fetchone()
        repetitions = (row[1] + 1 if is_correct else 0) if row else (1 if is_correct else 0)
        intervals = [1, 3, 7, 14]
        interval_days = intervals[min(repetitions, len(intervals)-1)]
        values = (f"+{interval_days} days", interval_days, repetitions, user_answer)
        if row:
            conn.execute(
                """UPDATE situation_trainer_review
                   SET due_date=date('now', ?), interval_days=?, repetitions=?, last_answer=?,
                       updated_at=CURRENT_TIMESTAMP WHERE id=?""",
                (*values, row[0])
            )
        else:
            conn.execute(
                """INSERT INTO situation_trainer_review
                   (situation,subtopic,level,mode,prompt,expected,due_date,interval_days,repetitions,last_answer)
                   VALUES (?,?,?,?,?,?,date('now', ?),?,?,?)""",
                (situation,subtopic,level,mode,prompt,expected,*values)
            )


def _assess_open_answer(question_en, question_ru, answer_en, level):
    """Optional meaning-aware feedback. Returns None if the model is unavailable."""
    import json
    import requests
    api_key = st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    if not api_key:
        return None
    prompt = (
        "You are a careful English speaking tutor. Assess whether the learner's answer "
        "meaningfully and appropriately responds to the question. Do not require exact "
        "model wording. Be forgiving of minor errors if meaning is clear, but identify "
        "important grammar or vocabulary errors. Return JSON only with keys: "
        "understood (boolean), corrected (string), explanation_ru (string), "
        "reply_tip_ru (string), follow_up_question_en (string), "
        "follow_up_question_ru (string), ask_back_question_en (string), and "
        "ask_back_question_ru (string). Use simple Russian. Do not invent what the "
        "learner meant. Create one short, natural follow-up question that continues "
        "the same real-life conversation at the learner's CEFR level. Also create "
        "one useful question the learner could ask the other person in return. "
        "The return question must fit this exact situation and the learner's answer. "
        "Give its natural English form and accurate Russian meaning.\n"
        f"CEFR level: {level}\nQuestion: {question_en}\nQuestion meaning: {question_ru}\n"
        f"Learner answer: {answer_en}"
    )
    try:
        response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
            headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            json={"contents":[{"parts":[{"text":prompt}]}],
                  "generationConfig":{"temperature":0.1,"responseMimeType":"application/json"}},
            timeout=25,
        )
        if response.status_code != 200:
            return None
        raw = response.json()["candidates"][0]["content"]["parts"][0]["text"]
        data = json.loads(raw)
        if not isinstance(data.get("understood"), bool):
            return None
        for field in (
            "corrected", "explanation_ru", "reply_tip_ru",
            "follow_up_question_en", "follow_up_question_ru",
            "ask_back_question_en", "ask_back_question_ru",
        ):
            if not isinstance(data.get(field), str):
                return None
        if not data["follow_up_question_en"].strip() or not data["follow_up_question_ru"].strip():
            return None
        if not data["ask_back_question_en"].strip() or not data["ask_back_question_ru"].strip():
            return None
        return data
    except Exception:
        return None





def _assess_pronunciation(audio_bytes, mime_type, target_text):
    """Use Gemini audio understanding to estimate what was spoken; not a phonetic accent score."""
    import base64
    import json
    import requests

    api_key = st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    if not api_key or not audio_bytes:
        return None
    prompt = (
        "You are a careful English pronunciation coach for a beginner. Listen to the "
        "learner's audio and compare what you can hear with the target sentence. "
        "Do not guess unclear words. Return JSON only with these keys: "
        "transcript (string: what you actually hear, use [unclear] if needed), "
        "match (boolean: the spoken words are substantially the target), "
        "feedback_ru (string: short practical feedback in Russian), "
        "difficult_words (string: up to three target words that may need practice), "
        "confidence (string: high, medium, or low). "
        "Do not claim to measure accent scientifically. If audio is unclear, say so "
        "and set match to false.\nTarget sentence: " + target_text
    )
    try:
        response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
            headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            json={
                "contents": [{
                    "parts": [
                        {"text": prompt},
                        {"inline_data": {
                            "mime_type": mime_type or "audio/wav",
                            "data": base64.b64encode(audio_bytes).decode("ascii"),
                        }},
                    ]
                }],
                "generationConfig": {
                    "temperature": 0.1,
                    "responseMimeType": "application/json",
                },
            },
            timeout=60,
        )
        if response.status_code != 200:
            return None
        raw = response.json()["candidates"][0]["content"]["parts"][0]["text"]
        data = json.loads(raw)
        if not isinstance(data.get("match"), bool):
            return None
        for field in ("transcript", "feedback_ru", "difficult_words", "confidence"):
            if not isinstance(data.get(field), str):
                return None
        return data
    except Exception:
        return None

def _assess_open_question(target_en, target_ru, learner_question, level):
    """Check whether the learner can ask a natural, situation-appropriate question."""
    import json
    import requests
    api_key = st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    if not api_key:
        return None
    prompt = (
        "You are an English speaking tutor. Assess whether the learner's English "
        "question correctly expresses the intended meaning. Accept natural alternative "
        "wording; do not require an exact match. Check that it is actually a question "
        "and that word order and auxiliary verbs are appropriate. Return JSON only "
        "with keys: correct (boolean), corrected (string), explanation_ru (string). "
        "Use simple Russian.\n"
        f"CEFR level: {level}\nIntended question: {target_en}\n"
        f"Intended meaning in Russian: {target_ru}\nLearner's question: {learner_question}"
    )
    try:
        response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent",
            headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
            json={"contents":[{"parts":[{"text":prompt}]}],
                  "generationConfig":{"temperature":0.1,"responseMimeType":"application/json"}},
            timeout=25,
        )
        if response.status_code != 200:
            return None
        data = json.loads(response.json()["candidates"][0]["content"]["parts"][0]["text"])
        if not isinstance(data.get("correct"), bool):
            return None
        if not all(isinstance(data.get(field), str) for field in ("corrected", "explanation_ru")):
            return None
        return data
    except Exception:
        return None

def _make_sentence(situation, level, subtopic=None, question_only=False):
    # Strict key: situation + subtopic + level. Never use another subtopic as fallback.
    subtopics = BANK.get(situation, {}).get("subtopics", [])
    if subtopic not in subtopics:
        return None

    if level in ("A1", "A2"):
        lesson = get_lesson(situation, subtopic, level)
        if not lesson:
            return None
        prompt_ru, model_en, grammar, question_en, question_ru, question_note = lesson
        return {
            "en": question_en if question_only else model_en,
            "ru": question_ru if question_only else prompt_ru,
            "grammar": question_note if question_only else grammar,
            "_lesson": lesson,
        }

    if level == "B1":
        pool = [item for item in B1_BANK.get(situation, []) if item[0] == subtopic]
        if not pool:
            return None
        history_key = f"_lesson_history_{situation}_{subtopic}_{level}_{'q' if question_only else 's'}"
        history = st.session_state.get(history_key, [])
        candidates = [item for item in pool if (item[4] if question_only else item[1]) not in history]
        if not candidates:
            history = []
            candidates = pool
        item = random.choice(candidates)
        if question_only:
            en, ru, grammar = item[4], item[5], item[6]
        else:
            en, ru, grammar = item[1], item[2], item[3]
        history.append(en)
        st.session_state[history_key] = history[-min(8, len(pool)):]
        return {"en": en, "ru": ru, "grammar": grammar}

    if level == "B2":
        # Do not recycle A1/A2 templates or B1 questions at B2.
        return None

    if question_only:
        return None

    # A1/A2/B2: use the matching position in this situation's own curriculum.
    # This removes the old random cross-subtopic selection.
    config = BANK[situation]
    templates = config.get("items", [])
    if not templates:
        return None
    template_index = SUBTOPIC_TEMPLATE_MAP.get(situation, {}).get(subtopic)
    if template_index is None or template_index >= len(templates):
        return None
    template = templates[template_index]

    en_template, ru_template, grammar, options = template
    values = {}
    fields = re.findall(r"\{([a-z_]+)\}", en_template)
    if fields:
        if not options:
            return None
        en_value, ru_value = random.choice(options)
        for field in fields:
            values[field] = en_value
            values[field + "_ru"] = ru_value
    try:
        en = en_template.format(**values)
        ru = ru_template.format(**values)
    except (KeyError, ValueError):
        return None
    return {"en": en, "ru": ru, "grammar": grammar}

@st.cache_data(show_spinner=False, ttl=86400, max_entries=500)
def _elevenlabs_audio(text, voice_id, api_key):
    """Generate and cache MP3 audio for a phrase."""
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128"
    payload = __import__("json").dumps({
        "text": text,
        "model_id": "eleven_multilingual_v2",
    }).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=payload,
        headers={"xi-api-key": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        return response.read()

def _speak(text, key, label="🔊 Слушать", rate=0.86):
    accent = st.session_state.get("unified_accent", "en-GB")
    voices = {
        "en-GB": ("Alice", "Xb7hH8MSUJpSbSDYk0k2"),
        "en-US": ("Bella", "hpp4J3VqNfWAUOO0d1Us"),
    }
    voice_name, voice_id = voices.get(accent, voices["en-GB"])
    button_key = "elevenlabs_" + re.sub(r"[^a-zA-Z0-9_]", "_", str(key))
    if st.button(label, key=button_key):
        # 1) Environment variables (standard deployment)
        api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()

        # 2) Streamlit secrets (standard Streamlit deployment)
        if not api_key:
            try:
                api_key = str(st.secrets.get("ELEVENLABS_API_KEY", "")).strip()
            except Exception:
                api_key = ""

        # 3) Google Colab Secrets (the app is launched inside a Colab runtime)
        if not api_key:
            try:
                from google.colab import userdata
                api_key = str(userdata.get("ELEVENLABS_API_KEY", "")).strip()
            except Exception:
                api_key = ""

        if not api_key:
            st.error(
                "Не найден ELEVENLABS_API_KEY. Проверь, что секрет создан в Colab "
                "под точным именем ELEVENLABS_API_KEY и для него включён Notebook access."
            )
            return
        try:
            with st.spinner(f"Готовлю озвучку голосом {voice_name}..."):
                audio = _elevenlabs_audio(str(text), voice_id, api_key)
            st.audio(audio, format="audio/mp3")
        except urllib.error.HTTPError as error:
            try:
                provider_details = error.read().decode("utf-8", errors="replace")[:1200]
            except Exception:
                provider_details = ""
            if error.code in (401, 403):
                message = "ElevenLabs отклонил ключ или доступ к голосу."
            elif error.code == 402:
                message = "В ElevenLabs недостаточно доступного лимита для генерации аудио."
            elif error.code == 429:
                message = "Слишком много запросов к ElevenLabs. Подожди немного и попробуй снова."
            else:
                message = f"Ошибка ElevenLabs (HTTP {error.code})."
            st.error(message)
            if provider_details:
                st.code(provider_details, language="json")
        except Exception as error:
            st.error("Ошибка при получении или показе аудио:")
            st.exception(error)

def _grammar_explanation(sentence):
    """Учебниковый разбор: правило, время, формула, порядок слов и перенос навыка."""
    en = sentence["en"].strip()
    ru = sentence["ru"].strip()
    low = en.casefold()

    st.markdown("### 1. Смысл предложения")
    st.write(f"**Английский:** {en}")
    st.write(f"**Перевод:** {ru}")

    # Специальный полноценный разбор конструкции B1:
    # Present Perfect + for + период времени, so + Present Simple.
    if re.search(r"\bi\s+have\s+lived\b", low) and " for most of my life" in low and ", so " in low:
        st.markdown("### 2. Какие грамматические правила здесь используются?")
        st.markdown("#### Правило № 1 — Present Perfect (настоящее совершённое время)")
        st.write("Фрагмент: **I have lived in Chirchiq for most of my life.**")
        st.write("Используем Present Perfect, когда действие началось в прошлом и связано с настоящим. В этом примере человек жил в Чирчике большую часть жизни и представляет этот период как жизненный опыт, который продолжается до настоящего момента.")
        st.markdown("**Формула:**")
        st.code("I / you / we / they + have + V3\nhe / she / it + has + V3")
        st.write("V3 — третья форма глагола. У правильных глаголов обычно добавляется -ed. У неправильных нужно выучить третью форму отдельно.")
        st.markdown("**Наш пример по частям:**")
        st.code("I + have + lived + in Chirchiq + for most of my life")
        st.write("- I — кто? Я.\n- have — вспомогательный глагол, необходимый для Present Perfect.\n- lived — третья форма глагола live (live — lived — lived).\n- in Chirchiq — где? В Чирчике.\n- for most of my life — как долго? Большую часть моей жизни.")
        st.markdown("**Правило FOR:**")
        st.write("For ставим перед промежутком времени: for two years — два года; for a long time — долгое время; for most of my life — большую часть моей жизни. Не путай: since указывает на начальную точку (since 2010 — с 2010 года), а for — на продолжительность.")
        st.markdown("#### Правило № 2 — Present Simple (простое настоящее время)")
        st.write("Фрагмент: **I know this city well.**")
        st.write("Present Simple здесь описывает факт и нынешнее состояние: я хорошо знаю этот город. Глагол know — глагол состояния, поэтому здесь не нужно говорить am knowing.")
        st.markdown("**Формула утверждения:**")
        st.code("I / you / we / they + V1\nhe / she / it + V1 + s")
        st.write("С I используем обычную форму know без окончания: I know. С he / she / it будет: He knows.")
        st.markdown("#### Как соединены две мысли — SO")
        st.write("So означает «поэтому» и вводит результат. Первая часть объясняет причину, вторая — результат:")
        st.code("Причина, so + результат\nI have lived here for years, so I know the city well.")
        st.write("В данном предложении длительная жизнь в городе — причина, а хорошее знание города — результат.")

        st.markdown("### 3. Разбор каждого слова")
        rows = [
            ("I", "я", "Личное местоимение: человек, который говорит о себе. Ставится перед вспомогательным глаголом."),
            ("have", "вспомогательное слово", "Помогает образовать Present Perfect. Здесь не переводится как отдельное «иметь»."),
            ("lived", "жил / прожил", "Третья форма live. После have в Present Perfect обязательно нужна форма V3."),
            ("in", "в", "Предлог перед названием города или места: in Chirchiq, in London."),
            ("Chirchiq", "Чирчик", "Название города; после in указывает, где человек жил."),
            ("for", "в течение / на протяжении", "Предлог продолжительности. После него указываем период времени."),
            ("most", "большую часть / большинство", "Слово количества. Most of my life — большую часть моей жизни."),
            ("of", "из / часть чего-либо", "Связывает most с тем, частью чего оно является."),
            ("my", "моей", "Притяжательное слово: показывает, что речь идёт о моей жизни."),
            ("life", "жизнь", "Существительное. My life — моя жизнь."),
            ("so", "поэтому", "Союз результата: соединяет причину и её следствие."),
            ("I", "я", "В начале второй части снова называем того, кто знает город."),
            ("know", "знаю", "Глагол состояния в Present Simple. С I используется форма know, без -s."),
            ("this", "этот", "Указательное слово: показывает на конкретный город, о котором говорим."),
            ("city", "город", "Существительное; вместе this city — этот город."),
            ("well", "хорошо", "Наречие: объясняет, насколько хорошо человек знает город. Обычно ставится после дополнения.")
        ]
        for word, meaning, explanation in rows:
            st.markdown(f"**{word}** — {meaning}")
            st.write(explanation)

        st.markdown("### 4. Порядок слов — как собрать предложение самому")
        st.markdown("**Первая часть: Present Perfect**")
        st.code("КТО? + HAVE/HAS + V3 + ГДЕ? + КАК ДОЛГО?\nI + have + lived + in Chirchiq + for most of my life.")
        st.markdown("**Вторая часть: Present Simple**")
        st.code("КТО? + ГЛАГОЛ + ЧТО? + КАК?\nI + know + this city + well.")
        st.write("В английском нельзя просто переставить русские слова в том же порядке. Сначала назови человека, затем правильно построй глагольную форму, а после добавь место, время или уточнение.")

        st.markdown("### 5. Наглядно: когда происходит действие?")
        st.markdown("""
        **Прошлое ───────────────────── Сейчас → Будущее**

        Начал жить в Чирчике ━━━━━━━━━━━━━ Живу здесь / мой жизненный период продолжается

        Present Perfect связывает прошлое с настоящим. Это не просто действие, которое полностью закончилось в прошлом.
        """)
        st.caption("Важно: если человек уже переехал и больше не живёт в Чирчике, контекст может потребовать Past Simple: I lived in Chirchiq for most of my life.")
        
        st.markdown("### 6. Создай похожие предложения по той же модели")
        st.write("Меняй город, период жизни и результат. Сохраняй грамматическую конструкцию.")
        examples = [
            ("I have worked here for five years, so I know the team well.", "Я работаю здесь пять лет, поэтому хорошо знаю команду."),
            ("I have studied English for two years, so I understand simple conversations.", "Я изучаю английский два года, поэтому понимаю простые разговоры."),
            ("I have driven in this city for many years, so I know the roads well.", "Я много лет вожу машину в этом городе, поэтому хорошо знаю дороги.")
        ]
        for example, translation in examples:
            st.markdown(f"**{example}**")
            st.write(translation)
        st.markdown("### 7. Проверь, понял ли ты правило")
        st.write("Попробуй самостоятельно сказать по-английски:")
        st.write("«Я работаю в этой компании три года, поэтому хорошо знаю свою работу».")
        st.caption("Подсказка: I have worked ... for three years, so ...")
        st.markdown("### 8. Главное, что нужно запомнить")
        st.write("1. Present Perfect = have / has + V3; связывает прошлое с настоящим.\n2. For + период времени; since + начальная точка.\n3. Present Simple описывает факт или состояние: I know.\n4. So = поэтому; после него строим обычное утвердительное предложение.")
        return

    st.markdown("### 2. Определи грамматическую конструкцию")
    # Базовые распознаваемые модели, чтобы ученик видел название правила и формулу,
    # а не получал только общий пересказ слов.
    rule = None
    if re.search(r"\b(am|is|are)\s+\w+ing\b", low):
        rule = ("Present Continuous — настоящее длительное время",
                "am / is / are + глагол-ing",
                "Действие происходит сейчас или в текущий период.",
                "I am learning English now. — Я сейчас учу английский.")
    elif re.search(r"\b(have|has)\s+\w+(ed|en)\b", low):
        rule = ("Present Perfect — настоящее совершённое время",
                "have / has + V3",
                "Есть связь прошлого действия с настоящим: результат, опыт или период до настоящего.",
                "I have finished my work. — Я закончил работу.")
    elif re.search(r"\b(was|were)\s+\w+ing\b", low):
        rule = ("Past Continuous — прошедшее длительное время",
                "was / were + глагол-ing",
                "Показывает процесс, который происходил в определённый момент в прошлом.",
                "I was driving at six. — В шесть я был за рулём.")
    elif re.search(r"\b(was|were)\b", low):
        rule = ("Past Simple глагола be — прошедшее время",
                "I / he / she / it + was; you / we / they + were",
                "Говорим о состоянии или месте в прошлом.",
                "I was at work yesterday. — Вчера я был на работе.")
    elif re.search(r"\b(will|won't)\b", low):
        rule = ("Future Simple — простое будущее время",
                "will + V1",
                "Говорим о будущем решении, прогнозе или обещании.",
                "I will call you tomorrow. — Я позвоню тебе завтра.")
    elif re.search(r"\b(did|didn't)\b", low):
        rule = ("Past Simple — простое прошедшее время",
                "did / didn't + V1 в вопросах и отрицаниях",
                "Говорим о завершённом действии в прошлом. После did основной глагол возвращается к V1.",
                "Did you work yesterday? — Ты работал вчера?")
    elif re.search(r"\b(do|does|don't|doesn't)\b", low):
        rule = ("Present Simple — простое настоящее время",
                "do / does + подлежащее + V1 (вопрос); don't / doesn't + V1 (отрицание)",
                "Используем для привычек, фактов и регулярных действий.",
                "Do you work here? — Ты работаешь здесь?")
    elif re.search(r"\b(can|could|should|must|would)\b", low):
        rule = ("Модальные глаголы",
                "can / could / should / must / would + V1",
                "После модального глагола ставим обычную форму глагола без to и без окончания -s.",
                "I can drive. — Я умею водить.")
    elif re.search(r"\b(i am|he is|she is|it is|we are|they are|you are)\b", low):
        rule = ("Глагол BE в настоящем времени",
                "I am; he / she / it is; you / we / they are",
                "Используется, чтобы сообщить, кто мы, какие мы или где находимся.",
                "I am tired. — Я устал.")
    if rule:
        st.markdown(f"**Название правила: {rule[0]}**")
        st.write(rule[2])
        st.markdown("**Формула:**")
        st.code(rule[1])
        st.markdown("**Похожий пример:**")
        st.write(rule[3])
    else:
        st.write("Для этого предложения нужно определить главную конструкцию по форме глагола и порядку слов. Ниже разберём слова и их роль.")

    st.markdown("### 3. Разбор каждого слова по порядку")
    known = {
        "i": "я — тот, кто говорит.",
        "you": "ты / вы — собеседник.",
        "we": "мы — говорящий и другие люди.",
        "they": "они — несколько людей или предметов.",
        "he": "он; she — она; it — оно / это.",
        "my": "мой / моя / моё; показывает принадлежность.",
        "your": "твой / ваш; показывает принадлежность.",
        "a": "неопределённый артикль перед одним исчисляемым предметом.",
        "an": "неопределённый артикль перед словом с гласным звуком в начале.",
        "the": "определённый артикль: речь о конкретном или уже известном предмете.",
        "in": "в; обычно перед городом, страной или местом.",
        "at": "в / у; часто перед точным временем или конкретной точкой.",
        "on": "на; также используется с днями и датами.",
        "for": "для; с периодом времени означает «в течение».",
        "since": "с определённого момента: since 2020 — с 2020 года.",
        "to": "частица перед начальной формой глагола или предлог направления.",
        "and": "и — соединяет слова или части предложения.",
        "but": "но — показывает противопоставление.",
        "because": "потому что — вводит причину.",
        "so": "поэтому — вводит результат.",
        "not": "не — помогает образовать отрицание.",
        "is": "форма be для he / she / it и одного предмета.",
        "am": "форма be, используемая с I.",
        "are": "форма be с you / we / they и множественным числом.",
        "have": "в Present Perfect — вспомогательный глагол; в других конструкциях может означать «иметь».",
        "has": "форма have с he / she / it; в Present Perfect — вспомогательный глагол.",
        "do": "вопросительный/отрицательный помощник Present Simple; иногда самостоятельный глагол «делать».",
        "does": "помощник Present Simple с he / she / it; после него глагол без -s.",
        "did": "помощник Past Simple; после него глагол в начальной форме V1.",
        "will": "помощник Future Simple; после него V1.",
        "can": "могу / умею; после can ставим V1 без to.",
        "could": "мог бы / могли бы; часто вежливая просьба.",
        "should": "следует / нужно; после should ставим V1 без to.",
        "would": "часто выражает вежливое желание или условность.",
        "well": "хорошо — наречие, описывает, как выполняется действие.",
        "very": "очень — усиливает следующее прилагательное или наречие.",
        "this": "этот / эта / это — указывает на конкретный предмет.",
        "that": "тот / та / то; также может вводить дополнительную мысль.",
        "what": "что / какой — вопросительное слово.",
        "where": "где / куда — вопросительное слово о месте.",
        "when": "когда — вопросительное слово о времени.",
        "why": "почему — вопрос о причине.",
        "how": "как — вопрос о способе или состоянии."
    }
    translations = globals().get("WORD_TRANSLATIONS", {})
    tokens = re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[0-9]+|[^\\w\\s]", en)
    for token in tokens:
        key = token.casefold()
        if re.fullmatch(r"[A-Za-z]+(?:['’][A-Za-z]+)?", token):
            if key in known:
                st.markdown(f"**{token}** — {known[key]}")
            elif key in translations:
                st.markdown(f"**{token}** — {translations[key]}. Посмотри, какую функцию это слово выполняет в данном предложении.")
            else:
                st.markdown(f"**{token}** — найди значение по общему переводу; это слово нужно понимать вместе с соседними словами.")
        else:
            st.caption(f"Знак **{token}** помогает разделить части мысли или показать интонацию.")

    st.markdown("### 4. Порядок слов и схема")
    if "?" in en:
        st.write("В вопросе порядок слов отличается от русского. Найди вопросительное слово (если оно есть), вспомогательный глагол или BE, затем человека и основное действие.")
        st.code("Вопросительное слово + помощник / BE + кто? + действие + остальные слова")
    else:
        st.write("В обычном утвердительном предложении сначала называем, кто выполняет действие или о ком идёт речь, затем ставим глагол в нужном времени.")
        st.code("КТО? + ГЛАГОЛ В НУЖНОМ ВРЕМЕНИ + ЧТО? / ГДЕ? / КОГДА? / КАК?")
    st.markdown("### 5. Как создать своё похожее предложение")
    st.write("1. Определи, что хочешь сообщить: факт, привычку, процесс сейчас, прошлое событие или будущее.\n2. Выбери соответствующее время и формулу.\n3. Поставь человека в начало.\n4. Измени глагол по формуле времени.\n5. Добавь место, время и уточнения.")
    st.markdown("### 6. Запомни")
    st.write("Не учи только готовую фразу. Назови время, произнеси его формулу, закрой образец и составь своё предложение с тем же правилом.")

def _translate_personal_sentence(russian, level):
    """Переводит личное русское предложение через уже подключённый Gemini."""
    import json
    import requests
    import time
    import random

    api_key = st.secrets.get("GEMINI_API_KEY", "") or st.secrets.get("GOOGLE_API_KEY", "")
    if not api_key:
        raise RuntimeError("Не найден ключ Gemini. Добавь GEMINI_API_KEY в Streamlit Cloud → Settings → Secrets.")

    prompt = f"""
Ты — внимательный преподаватель английского языка.
Переведи текст ученика с русского на естественный, грамматически правильный английский.
Уровень ученика: {level}.
Сохрани исходный смысл. Не добавляй новых фактов. Если текст содержит несколько предложений,
переведи все предложения в том же порядке.
Верни только JSON такого вида:
{{
  "english": "точный английский перевод",
  "grammar": "очень простое объяснение по-русски: как построено предложение и почему слова стоят именно так"
}}
Русский текст:
{russian}
"""
    # Основная модель и запасная модель для перевода.
    model_ids = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]
    response = None
    last_error = ""
    for model_id in model_ids:
        endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model_id}:generateContent"
        # Для каждой модели делаем до двух попыток при временной перегрузке.
        for attempt in range(2):
            try:
                candidate = requests.post(
                    endpoint,
                    headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
                    json={
                        "contents":[{"parts":[{"text":prompt}]}],
                        "generationConfig":{"temperature":0.2,"responseMimeType":"application/json"}
                    },
                    timeout=60
                )
            except requests.RequestException as exc:
                last_error = str(exc)
                if attempt == 0:
                    time.sleep(1.5)
                    continue
                break

            if candidate.status_code == 200:
                response = candidate
                break

            try:
                detail = candidate.json().get("error", {}).get("message", candidate.text[:300])
            except Exception:
                detail = candidate.text[:300]
            last_error = f"{model_id}: {detail}"

            if candidate.status_code in (408, 429, 500, 502, 503, 504) and attempt == 0:
                time.sleep(2)
                continue

            # На перегрузке/временной ошибке переходим к запасной модели.
            if candidate.status_code in (408, 429, 500, 502, 503, 504):
                break

            # Ошибки ключа, доступа или неверного запроса не маскируем запасной моделью.
            raise RuntimeError("Не удалось перевести предложение: " + detail)

        if response is not None:
            break

    if response is None:
        raise RuntimeError(
            "Сейчас обе модели Gemini временно недоступны. "
            "Твоё предложение не удалено. Попробуй ещё раз немного позже. "
            + last_error
        )
    try:
        result = json.loads(response.json()["candidates"][0]["content"]["parts"][0]["text"])
        english = str(result.get("english", "")).strip()
        grammar = str(result.get("grammar", "")).strip()
        if not english:
            raise ValueError("empty translation")
        return english, grammar
    except Exception as exc:
        raise RuntimeError("ИИ вернул неполный перевод. Попробуй ещё раз.") from exc


def _render_personal_sentence_favorites():
    st.markdown("### ⭐ Мои предложения — избранное")
    st.caption("Добавляй свои предложения на русском. Они сохранятся в твоём избранном, а потом ты сможешь собирать английский вариант из слов.")
    with st.form("personal_sentence_favorite_form"):
        russian_text = st.text_area(
            "Напиши своё предложение на русском",
            placeholder="Например: Я хочу найти хорошую работу.",
            height=90
        )
        favorite_level = st.selectbox("Уровень английского для перевода", ["A1", "A2", "B1", "B2"], index=0)
        add_favorite = st.form_submit_button("⭐ Добавить в избранное", type="primary")

    if add_favorite:
        if not russian_text.strip():
            st.warning("Сначала напиши предложение на русском.")
        else:
            try:
                with st.spinner("Готовлю английский перевод..."):
                    english, grammar = _translate_personal_sentence(russian_text.strip(), favorite_level)
                with sqlite3.connect(DB_PATH) as conn:
                    conn.execute(
                        "INSERT OR IGNORE INTO personal_sentence_favorites (russian,english,grammar,level) VALUES (?,?,?,?)",
                        (russian_text.strip(), english, grammar, favorite_level)
                    )
                st.success("Сохранено в твоём избранном!")
                st.rerun()
            except Exception as exc:
                st.error(str(exc))
                st.info("Твой текст не потерян: он остался в поле ввода, пока ты не закроешь страницу.")

    with sqlite3.connect(DB_PATH) as conn:
        favorites = conn.execute(
            "SELECT id,russian,english,grammar,level FROM personal_sentence_favorites ORDER BY id DESC"
        ).fetchall()

    if not favorites:
        st.info("Избранное пока пустое. Добавь первое предложение выше.")
        return

    labels = {row[0]: f"{row[1][:65]} · {row[4]}" for row in favorites}
    chosen_id = st.selectbox(
        "Выбери предложение из избранного",
        [row[0] for row in favorites],
        format_func=lambda favorite_id: labels[favorite_id],
        key="personal_favorite_choice"
    )
    selected = next(row for row in favorites if row[0] == chosen_id)
    _, russian, english, grammar, favorite_level = selected

    st.markdown("#### Собери английское предложение")
    st.markdown(f"## {russian}")
    st.caption(f"Уровень {favorite_level}")
    tokens = re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[0-9]+|[^\\w\\s]", english)
    order_key = f"personal_favorite_order_{chosen_id}"
    picked_key = f"personal_favorite_picked_{chosen_id}"
    source_key = order_key + "_source"
    if st.session_state.get(source_key) != english:
        order = list(range(len(tokens)))
        random.shuffle(order)
        st.session_state[order_key] = order
        st.session_state[picked_key] = []
        st.session_state[source_key] = english

    picked = st.session_state.get(picked_key, [])
    assembled = " ".join(tokens[index] for index in picked)
    st.write("**Твоя сборка:**")
    st.info(assembled if assembled else "Нажимай на слова в правильном порядке.")
    with st.container(key="favorite_sentence_word_bank"):
        cols = st.columns(4)
        for position, token_id in enumerate(st.session_state[order_key]):
            if token_id not in picked and cols[position % 4].button(
                tokens[token_id], key=f"personal_favorite_word_{chosen_id}_{token_id}", use_container_width=True
            ):
                st.session_state[picked_key].append(token_id)
                st.rerun()

    undo_col, clear_col, check_col = st.columns(3)
    if undo_col.button("Отменить", key=f"personal_favorite_undo_{chosen_id}", disabled=not picked):
        st.session_state[picked_key] = picked[:-1]
        st.rerun()
    if clear_col.button("Очистить", key=f"personal_favorite_clear_{chosen_id}"):
        st.session_state[picked_key] = []
        st.rerun()
    if check_col.button("Проверить", type="primary", key=f"personal_favorite_check_{chosen_id}"):
        normalize = lambda value: " ".join(re.findall(r"[a-zа-яё0-9']+", value.casefold()))
        if normalize(assembled) == normalize(english):
            st.success("Правильно! Ты собрал предложение.")
        else:
            st.error("Попробуй ещё раз. Правильный вариант: " + english)

    _speak(english, f"personal_favorite_speak_{chosen_id}", "🔊 Прослушать английский вариант")
    with st.expander("📖 Перевод и простое объяснение"):
        st.write("**Английский вариант:** " + english)
        if grammar:
            st.write(grammar)

    if st.button("Удалить из избранного", key=f"personal_favorite_delete_{chosen_id}"):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("DELETE FROM personal_sentence_favorites WHERE id=?", (chosen_id,))
        for key in (order_key, picked_key, source_key):
            st.session_state.pop(key, None)
        st.rerun()


def render_life_situation_trainer(save_result=None):
    ensure_tables()
    st.subheader("Тренажёр жизненных ситуаций")
    st.caption("Один тренажёр для разных ситуаций. Меняй ситуацию в верхнем меню — задания переключатся вместе с ней.")
    situation = st.selectbox("Выбери жизненную ситуацию", list(BANK.keys()), key="unified_situation")
    config = BANK[situation]
    subtopic = st.selectbox("Выбери подтему", config["subtopics"], key=f"unified_subtopic_{situation}")
    level = st.selectbox("Уровень английского", ["A1","A2","B1","B2"], key="unified_level")
    modes = ["Собираю предложение из слов", "Перевожу самостоятельно", "Слушаю и записываю", "Произношение", "Понимаю вопрос", "Сам задаю вопрос", "Отвечаю своими словами"]
    mode = st.radio("Режим тренировки", modes, horizontal=True, key="unified_mode")
    st.divider()

    with st.expander("⭐ Мои предложения — избранное", expanded=False):
        _render_personal_sentence_favorites()

    state = f"unified_v2_{situation}_{subtopic}_{level}"  # reset stale low-quality exercises from old sessions
    if state not in st.session_state:
        st.session_state[state] = _make_sentence(situation, level, subtopic)
    current = st.session_state[state]
    if current is None:
        st.info(f"Для уровня {level} и подтемы «{subtopic}» пока готовятся отдельные проверенные задания. Мы не будем показывать случайные предложения из других тем.")
        st.caption("Выбери другую подтему или уровень, для которых уже есть подходящий материал.")
        return
    study_sentence = current
    note_mode = mode
    st.markdown(f"### {situation} · {subtopic}")
    st.caption(f"Уровень {level} · {mode}")
    if level in ("A1", "A2"):
        dialogue = get_dialogue(situation, subtopic, level, lesson=current.get("_lesson"))
        if dialogue:
            with st.expander("🗣️ Мини-диалог этой ситуации", expanded=False):
                for turn in dialogue:
                    st.markdown(f"**{turn['speaker']}:** {turn['en']}")
                    st.caption(turn["ru"])
                    _speak(turn["en"], f"dialogue_{state}_{turn['speaker']}")

    if mode == "Собираю предложение из слов":
        # One clear exercise: show the complete Russian sentence, then assemble
        # its English translation from shuffled word tiles. Punctuation stays
        # attached to words, so it never appears as a confusing separate tile.
        st.markdown("#### 🇷🇺 Предложение на русском")
        st.markdown(f"## {current['ru']}")
        st.caption("Прочитай предложение. Затем собери его английский перевод, нажимая на слова в правильном порядке.")
        tokens = re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?(?:[.,!?;:]?)|[0-9]+(?:[.,!?;:]?)", current["en"])
        order_key, picked_key = state + "_order", state + "_picked"
        if order_key not in st.session_state or st.session_state.get(order_key + "_source") != current["en"]:
            order = list(range(len(tokens)))
            random.shuffle(order)
            if len(order) > 1 and order == list(range(len(tokens))):
                order.reverse()
            st.session_state[order_key] = order
            st.session_state[picked_key] = []
            st.session_state[order_key + "_source"] = current["en"]
            st.session_state.pop(state + "_feedback", None)

        picked = st.session_state[picked_key]
        st.markdown("#### 🇬🇧 Собери предложение на английском")
        assembled = " ".join(tokens[i] for i in picked)
        st.info(assembled if assembled else "Нажимай на английские слова ниже — одно за другим.")
        st.caption("Доступные английские слова:")
        cols = st.columns(4)
        for pos, token_id in enumerate(st.session_state[order_key]):
            if token_id not in picked:
                if cols[pos % 4].button(tokens[token_id], key=f"{state}_word_{token_id}", use_container_width=True):
                    st.session_state[picked_key].append(token_id)
                    st.rerun()

        a, b, c = st.columns(3)
        if a.button("↩️ Отменить последнее", key=state + "_undo", disabled=not picked, use_container_width=True):
            st.session_state[picked_key] = picked[:-1]
            st.rerun()
        if b.button("Очистить", key=state + "_clear", use_container_width=True):
            st.session_state[picked_key] = []
            st.session_state.pop(state + "_feedback", None)
            st.rerun()
        if c.button("Проверить", type="primary", key=state + "_check", use_container_width=True):
            assembled = " ".join(tokens[i] for i in picked)
            norm = lambda value: " ".join(re.findall(r"[a-z0-9']+", value.casefold()))
            ok = norm(assembled) == norm(current["en"])
            st.session_state[state + "_feedback"] = (ok, assembled)
            if save_result:
                save_result(current["en"], f"situation:{situation}:{level}:builder", assembled, ok)
            _schedule_situation_review(situation, subtopic, level, "Сборка", current["ru"], current["en"], assembled, ok)
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute(
                    "INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                    (situation, subtopic, level, "Сборка", current["ru"], current["en"], assembled, int(ok)),
                )
        # Listening must be available before checking the answer as well as afterwards.
        _speak(current["en"], "tts_builder_" + state, "🔊 Прослушать правильное предложение")
        feedback = st.session_state.get(state + "_feedback")
        if feedback:
            if feedback[0]:
                st.success("Отлично! Ты правильно собрал английское предложение.")
            else:
                st.error("Пока не получилось. Правильный английский вариант:")
                st.markdown("### " + current["en"])
    elif mode in ("Понимаю вопрос", "Сам задаю вопрос", "Отвечаю своими словами"):
        if level not in ("A1", "A2", "B1"):
            st.info("Проверенные вопросы для этой подтемы пока готовятся для выбранного уровня. Мы не будем подставлять материал другого уровня.")
            return
        qkey = state + "_question"
        if qkey not in st.session_state:
            st.session_state[qkey] = _make_sentence(situation, level, subtopic, question_only=True)
        q_data = st.session_state[qkey]
        if q_data is None:
            st.info(f"Для уровня {level} и подтемы «{subtopic}» ещё нет проверенного вопроса. Выбери другой режим.")
            return
        q_en, q_ru, q_grammar = q_data["en"], q_data["ru"], q_data["grammar"]
        study_sentence = {"en": q_en, "ru": q_ru, "grammar": q_grammar}
        if mode == "Произношение":
            st.markdown("#### 🎙️ Произнеси фразу вслух")
            st.markdown("### " + q_en)
            st.caption(q_ru)
            _speak(q_en, "tts_pronunciation_target_" + state, "🔊 Послушать образец", rate=0.82)
            st.caption(
                "Нажми на запись, произнеси предложение целиком и останови запись. "
                "Система распознает услышанные слова и даст подсказки."
            )
            if hasattr(st, "audio_input"):
                pronunciation_audio = st.audio_input("Записать произношение", key=state + "_pronunciation_audio")
                if st.button("Проверить произношение", type="primary", key=state + "_pronunciation_check"):
                    if pronunciation_audio is not None:
                        pronunciation_result = _assess_pronunciation(
                            pronunciation_audio.getvalue(),
                            getattr(pronunciation_audio, "type", "audio/wav"),
                            q_en,
                        )
                        st.session_state[state + "_pronunciation_result"] = pronunciation_result
                        if pronunciation_result:
                            with sqlite3.connect(DB_PATH) as conn:
                                conn.execute(
                                    "INSERT INTO situation_trainer_attempts "
                                    "(situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) "
                                    "VALUES (?,?,?,?,?,?,?,?)",
                                    (
                                        situation, subtopic, level, "Произношение",
                                        q_en, q_en, pronunciation_result["transcript"],
                                        int(pronunciation_result["match"]),
                                    ),
                                )
                    else:
                        st.session_state[state + "_pronunciation_result"] = None
                        st.warning("Сначала запиши свою речь.")
                pronunciation_result = st.session_state.get(state + "_pronunciation_result")
                if pronunciation_result:
                    (st.success if pronunciation_result["match"] else st.warning)(
                        "Распознанная фраза близка к образцу."
                        if pronunciation_result["match"]
                        else "Распознанная фраза отличается от образца."
                    )
                    st.markdown("**Система услышала:** " + pronunciation_result["transcript"])
                    st.caption(pronunciation_result["feedback_ru"])
                    if pronunciation_result["difficult_words"].strip():
                        st.caption("Слова для тренировки: " + pronunciation_result["difficult_words"])
                    st.caption("Уверенность распознавания: " + pronunciation_result["confidence"])
                    st.info(
                        "Это ориентировочная проверка по распознанной речи, "
                        "а не лабораторная оценка акцента или фонетики."
                    )
                elif pronunciation_result is None and state + "_pronunciation_result" in st.session_state:
                    st.warning("Не удалось разобрать запись. Попробуй записать фразу ещё раз.")
            else:
                st.warning("Для записи речи нужна более новая версия Streamlit с поддержкой audio_input.")
            return
        elif mode == "Слушаю и записываю":
            st.markdown("#### 🎧 Прослушай и запиши услышанное")
            st.caption("Не смотри на английский текст. Сначала послушай фразу, затем запиши её по памяти.")
            slow_col, normal_col = st.columns(2)
            with slow_col:
                _speak(q_en, "tts_listen_slow_" + state, "🐢 Медленно", rate=0.68)
            with normal_col:
                _speak(q_en, "tts_listen_normal_" + state, "▶️ Обычная скорость", rate=0.9)
            st.caption("Можно прослушать несколько раз. Перевод и правильная запись появятся после проверки.")
            expected = q_en
            input_label = "Запиши услышанную английскую фразу"
        elif mode == "Понимаю вопрос":
            st.markdown("#### Прочитай вопрос и переведи его")
            st.markdown(f"## {q_en}")
            _speak(q_en, "tts_question_understand")
            st.caption("Напиши значение этого вопроса по-русски.")
            expected = q_ru
            input_label = "Перевод вопроса"
        elif mode == "Сам задаю вопрос":
            st.markdown("#### Составь вопрос на английском")
            st.markdown(f"## {q_ru}")
            st.caption("Напиши вопрос по-английски.")
            expected = q_en
            input_label = "Твой английский вопрос"
        else:
            st.markdown("#### Ответь собеседнику")
            st.markdown(f"## {q_en}")
            st.caption(q_ru)
            _speak(q_en, "tts_question_to_answer")
            st.write("Ответь своими словами. Автоматически правильным ответ не считается, пока его смысл не проверен.")
            expected = None
            input_label = "Твой ответ на английском"
        typed = st.text_input(input_label, key=state+"_question_input")
        if st.button("Проверить", type="primary", key=state+"_question_check"):
            if mode == "Отвечаю своими словами":
                assessment = _assess_open_answer(q_en, q_ru, typed, level) if typed.strip() else None
                ok = bool(assessment and assessment["understood"])
                st.session_state[state+"_open_assessment"] = assessment
                st.session_state[state+"_question_feedback"] = (ok, None)
                if assessment:
                    with sqlite3.connect(DB_PATH) as conn:
                        conn.execute("INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                            (situation,subtopic,level,mode,q_en,assessment["corrected"],typed,int(ok)))
            else:
                norm = lambda value: " ".join(re.findall(r"[a-zа-яё0-9]+", value.casefold()))
                ok = bool(typed.strip()) and norm(typed) == norm(expected)
                st.session_state[state+"_question_feedback"] = (ok, expected)
                if save_result and typed.strip():
                    save_result(expected or q_en, f"situation:{situation}:{level}:question_practice", typed, ok)
                if typed.strip():
                    prompt_text = q_ru if mode == "Сам задаю вопрос" else q_en
                    _schedule_situation_review(situation, subtopic, level, mode, prompt_text, expected, typed, ok)
                with sqlite3.connect(DB_PATH) as conn:
                    conn.execute("INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                        (situation,subtopic,level,mode,q_en,expected,typed,int(ok)))
        feedback = st.session_state.get(state+"_question_feedback")
        if feedback:
            if mode == "Отвечаю своими словами":
                if typed.strip():
                    assessment = st.session_state.get(state+"_open_assessment")
                    _speak(typed, "tts_user_answer")
                    if assessment:
                        (st.success if assessment["understood"] else st.warning)(
                            "Ответ подходит по смыслу." if assessment["understood"] else "Попробуй улучшить ответ."
                        )
                        st.markdown("**Более естественный вариант:** " + assessment["corrected"])
                        st.caption(assessment["explanation_ru"])
                        st.caption(assessment["reply_tip_ru"])
                        st.divider()
                        st.markdown("**🗣️ Продолжим разговор**")
                        follow_up_en = assessment["follow_up_question_en"]
                        follow_up_ru = assessment["follow_up_question_ru"]
                        st.markdown("### " + follow_up_en)
                        st.caption(follow_up_ru)
                        _speak(follow_up_en, "tts_follow_up_" + state)
                        follow_up_key = state + "_follow_up_input"
                        follow_up_answer = st.text_input(
                            "Ответь на следующий вопрос по-английски",
                            key=follow_up_key,
                        )
                        if st.button("Проверить ответ в диалоге", key=state + "_follow_up_check"):
                            follow_up_assessment = (
                                _assess_open_answer(
                                    follow_up_en, follow_up_ru, follow_up_answer, level
                                )
                                if follow_up_answer.strip() else None
                            )
                            st.session_state[state + "_follow_up_assessment"] = follow_up_assessment
                            if follow_up_assessment:
                                with sqlite3.connect(DB_PATH) as conn:
                                    conn.execute(
                                        "INSERT INTO situation_trainer_attempts "
                                        "(situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) "
                                        "VALUES (?,?,?,?,?,?,?,?)",
                                        (
                                            situation, subtopic, level, "Продолжение диалога",
                                            follow_up_en, follow_up_assessment["corrected"],
                                            follow_up_answer,
                                            int(follow_up_assessment["understood"]),
                                        ),
                                    )
                        follow_up_result = st.session_state.get(state + "_follow_up_assessment")
                        if follow_up_result is not None:
                            if follow_up_result:
                                (st.success if follow_up_result["understood"] else st.warning)(
                                    "Ответ подходит по смыслу." if follow_up_result["understood"]
                                    else "Попробуй улучшить ответ."
                                )
                                st.markdown(
                                    "**Более естественный вариант:** "
                                    + follow_up_result["corrected"]
                                )
                                st.caption(follow_up_result["explanation_ru"])
                            else:
                                st.warning(
                                    "Проверка продолжения сейчас недоступна. "
                                    "Попробуй ещё раз позже."
                                )

                        st.divider()
                        st.markdown("**↩️ Теперь задай встречный вопрос**")
                        st.caption(
                            "В настоящем разговоре важно не только отвечать, "
                            "но и самому интересоваться собеседником."
                        )
                        st.write("**Попробуй спросить:** " + assessment["ask_back_question_ru"])
                        ask_back_key = state + "_ask_back_input"
                        ask_back_answer = st.text_input(
                            "Сформулируй встречный вопрос на английском",
                            key=ask_back_key,
                        )
                        if st.button("Проверить встречный вопрос", key=state + "_ask_back_check"):
                            if ask_back_answer.strip():
                                ask_back_assessment = _assess_open_question(
                                    assessment["ask_back_question_en"],
                                    assessment["ask_back_question_ru"],
                                    ask_back_answer,
                                    level,
                                )
                                st.session_state[state + "_ask_back_assessment"] = ask_back_assessment
                                with sqlite3.connect(DB_PATH) as conn:
                                    conn.execute(
                                        "INSERT INTO situation_trainer_attempts "
                                        "(situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) "
                                        "VALUES (?,?,?,?,?,?,?,?)",
                                        (
                                            situation, subtopic, level, "Встречный вопрос",
                                            assessment["ask_back_question_ru"],
                                            assessment["ask_back_question_en"],
                                            ask_back_answer,
                                            int(bool(ask_back_assessment and ask_back_assessment["correct"])),
                                        ),
                                    )
                            else:
                                st.session_state[state + "_ask_back_assessment"] = None
                        ask_back_result = st.session_state.get(state + "_ask_back_assessment")
                        if ask_back_result is not None:
                            if ask_back_result:
                                (st.success if ask_back_result["correct"] else st.warning)(
                                    "Отлично! Вопрос составлен правильно по смыслу."
                                    if ask_back_result["correct"]
                                    else "Смысл понятен не полностью. Посмотри исправленный вариант."
                                )
                                st.markdown("**Естественный вариант:** " + ask_back_result["corrected"])
                                st.caption(ask_back_result["explanation_ru"])
                            else:
                                st.warning("Проверка встречного вопроса сейчас недоступна. Попробуй позже.")
                    else:
                        st.warning("Проверка смысла сейчас недоступна. Ответ не оценён; попробуй ещё раз позже.")
                else:
                    st.warning("Напиши хотя бы короткий ответ.")
            elif feedback[0]:
                st.success("Правильно! Ты верно распознал фразу на слух.")
                if mode == "Слушаю и записываю":
                    st.markdown("**Ты услышал:** " + typed)
                    st.markdown("**Правильная запись:** " + q_en)
                    st.caption("Перевод: " + q_ru)
                _speak(q_en, "tts_question_correct")
            else:
                st.error("Пока есть ошибка. Правильный вариант: " + str(feedback[1]))
                if mode == "Слушаю и записываю":
                    st.caption("Перевод: " + q_ru)
                    _speak(q_en, "tts_listen_reveal_" + state)
    else:
        st.markdown("#### Переведи самостоятельно")
        st.markdown(f"## {current['ru']}")
        answer_key = state+"_typed"
        typed = st.text_input("Напиши свой вариант на английском", key=answer_key)
        if st.button("Проверить перевод", type="primary", key=state+"_typed_check"):
            norm = lambda value: " ".join(re.findall(r"[a-z0-9']+", value.casefold()))
            ok = bool(typed.strip()) and norm(typed) == norm(current["en"])
            st.session_state[state+"_typed_feedback"] = (ok,current["en"])
            if save_result and typed.strip(): save_result(current["en"], f"situation:{situation}:{level}:translation", typed, ok)
            if typed.strip(): _schedule_situation_review(situation, subtopic, level, "Самостоятельный перевод", current["ru"], current["en"], typed, ok)
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute("INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                    (situation,subtopic,level,"Самостоятельный перевод",current["ru"],current["en"],typed,int(ok)))
        feedback = st.session_state.get(state+"_typed_feedback")
        if feedback:
            if feedback[0]: st.success("Правильно! Ты самостоятельно перевёл предложение.")
            else: st.error("Пока есть ошибки. Правильный вариант: " + feedback[1])
            _speak(current["en"], "tts_translation")

    with st.expander("📚 Словарь именно этого предложения", expanded=False):
        vocabulary = _current_sentence_vocabulary(study_sentence["en"])
        st.caption("Здесь собраны слова из текущего предложения. Это справочник: знакомиться с переводом можно в любой момент, запоминать всё сразу не нужно.")
        for index, (english, russian) in enumerate(vocabulary, start=1):
            ipa = _current_sentence_ipa(english)
            st.markdown(f"**{english}** — {russian}")
            st.caption(ipa)
            _speak(english, "tts_current_vocab_"+str(index), "🔊 Прослушать слово")
        phrases = _current_sentence_phrases(study_sentence["en"])
        if phrases:
            st.markdown("#### Полезные выражения из предложения")
            for index, (phrase, meaning) in enumerate(phrases, start=1):
                st.markdown(f"**{phrase}** — {meaning}")
                _speak(phrase, "tts_current_phrase_"+str(index), "🔊 Прослушать выражение")
    with st.expander("📖 Разбор грамматики простыми словами"):
        _grammar_explanation(study_sentence)

    # Личная заметка: сохраняем именно то предложение или вопрос, который сейчас изучается.
    note_prompt = study_sentence["ru"]
    note_expected = study_sentence["en"]
    if mode == "Отвечаю своими словами":
        note_prompt = q_en + " — " + q_ru
        note_expected = "Ответь на английском своими словами: " + q_en
    if st.button("⭐ Добавить это задание в заметки", key=state+"_save_note"):
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""INSERT OR IGNORE INTO situation_trainer_notes
                (situation,subtopic,level,mode,prompt,expected,grammar)
                VALUES (?,?,?,?,?,?,?)""",
                (situation,subtopic,level,mode,note_prompt,note_expected,study_sentence.get("grammar","")))
        st.success("Сохранено в твоих заметках!")

    with st.expander("🧠 Повторение ошибок по расписанию"):
        with sqlite3.connect(DB_PATH) as conn:
            due_reviews = conn.execute(
                """SELECT id,situation,subtopic,level,mode,prompt,expected,interval_days
                   FROM situation_trainer_review WHERE due_date<=date('now')
                   ORDER BY due_date,id LIMIT 30"""
            ).fetchall()
        if not due_reviews:
            st.success("На сегодня повторений нет. Ошибки будут появляться здесь по расписанию.")
        else:
            labels = {row[0]: f"{row[1]} · {row[2]} · {row[5][:55]}" for row in due_reviews}
            chosen_id = st.selectbox("Выбери карточку для повторения",
                [row[0] for row in due_reviews],
                format_func=lambda item_id: labels[item_id], key=state+"_review_choice")
            card = next(row for row in due_reviews if row[0] == chosen_id)
            st.caption(f"{card[1]} · {card[2]} · {card[3]} · прошлый интервал: {card[7]} дн.")
            review_label = "Переведи на русский:" if card[4] == "Понимаю вопрос" else "Составь английский вопрос:" if card[4] == "Сам задаю вопрос" else "Переведи на английский:"
            st.markdown(f"**{review_label}**")
            st.write(card[5])
            review_input = st.text_input("Твой ответ", key=state+f"_review_answer_{chosen_id}")
            if st.button("Проверить повторение", key=state+"_review_check"):
                clean = lambda value: " ".join(re.findall(r"[a-z0-9']+", value.casefold()))
                review_ok = bool(review_input.strip()) and clean(review_input) == clean(card[6])
                _schedule_situation_review(card[1],card[2],card[3],card[4],card[5],card[6],review_input,review_ok)
                if review_ok:
                    st.success("Отлично! Интервал до следующего повторения увеличен.")
                else:
                    st.error("Нужно повторить ещё раз. Правильный вариант: " + card[6])

    with st.expander("📝 Мои заметки — повторить сохранённые задания"):
        with sqlite3.connect(DB_PATH) as conn:
            saved_notes = conn.execute("""SELECT id,situation,subtopic,level,mode,prompt,expected,grammar
                FROM situation_trainer_notes ORDER BY id DESC""").fetchall()
        if not saved_notes:
            st.info("Здесь пока пусто. Нажми «Добавить это задание в заметки», чтобы сохранить трудное или важное место.")
        else:
            note_labels = {
                row[0]: f"{row[1]} · {row[2]} · {row[5][:65]}"
                for row in saved_notes
            }
            chosen_note_id = st.selectbox("Выбери задание для повторения",
                [row[0] for row in saved_notes],
                format_func=lambda note_id: note_labels[note_id],
                key=state+"_note_choice")
            selected_note = next(row for row in saved_notes if row[0] == chosen_note_id)
            st.caption(f"{selected_note[1]} · {selected_note[2]} · уровень {selected_note[3]}")
            st.markdown(f"**Задание:** {selected_note[5]}")
            repeat_answer = st.text_input("Вспомни английский вариант и напиши его здесь",
                key=state+f"_note_answer_{chosen_note_id}")
            if st.button("Проверить заметку", key=state+"_note_check"):
                clean = lambda value: " ".join(re.findall(r"[a-z0-9']+", value.casefold()))
                if clean(repeat_answer) == clean(selected_note[6]):
                    st.success("Верно! Ты вспомнил предложение.")
                else:
                    st.error("Попробуй ещё раз. Правильный вариант: " + selected_note[6])
                if selected_note[7]:
                    st.caption("Подсказка по грамматике: " + selected_note[7])
            if st.button("Удалить выбранную заметку", key=state+"_note_delete"):
                with sqlite3.connect(DB_PATH) as conn:
                    conn.execute("DELETE FROM situation_trainer_notes WHERE id=?", (chosen_note_id,))
                st.rerun()

    if st.button("Следующее задание →", type="primary", key=state+"_next"):
        if mode in ("Понимаю вопрос", "Сам задаю вопрос", "Отвечаю своими словами"):
            st.session_state[state+"_question"] = _make_sentence(situation, level, subtopic, question_only=True)
        else:
            st.session_state[state] = _make_sentence(situation, level, subtopic)
        for suffix in ["_order","_picked","_feedback","_typed_feedback","_typed","_question_input","_question_feedback"]:
            st.session_state.pop(state+suffix, None)
        if mode not in ("Понимаю вопрос", "Сам задаю вопрос", "Отвечаю своими словами"):
            st.session_state.pop(state+"_question", None)
        st.rerun()

    with st.expander("📊 Статистика по ситуациям"):
        with sqlite3.connect(DB_PATH) as conn:
            rows = conn.execute("""SELECT situation, level, mode, COUNT(*), SUM(is_correct)
                FROM situation_trainer_attempts GROUP BY situation, level, mode
                ORDER BY situation, level, mode""").fetchall()
        if rows:
            for name, row_level, row_mode, total, correct in rows:
                st.write(f"**{name} · {row_level} · {row_mode}:** {correct}/{total} правильно ({round(100*correct/total)}%).")
        else:
            st.info("Статистика появится после первых проверенных заданий.")