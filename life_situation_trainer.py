import random
import re
import sqlite3
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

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

def _current_sentence_vocabulary(sentence):
    words = re.findall(r"[A-Za-z]+(?:['’-][A-Za-z]+)?", sentence)
    result = []
    seen = set()
    for word in words:
        key = word.casefold()
        if key not in seen:
            seen.add(key)
            result.append((word, WORD_TRANSLATIONS.get(key, "слово из этого предложения")))
    return result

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

def _make_sentence(situation, level):
    # Не показываем одно и то же задание снова, пока есть другие варианты.
    history_key = f"_sentence_history_{situation}_{level}"
    history = st.session_state.get(history_key, [])
    template_pool = BANK[situation]["items"]
    candidates = [item for item in template_pool if item[0] not in history]
    if not candidates:
        history = []
        candidates = template_pool
    template = random.choice(candidates)
    en_template, ru_template, grammar, options = template
    values = {}
    fields = re.findall(r"\{([a-z_]+)\}", en_template)
    if fields and options:
        en_value, ru_value = random.choice(options)
        for field in fields:
            values[field] = en_value
            values[field + "_ru"] = ru_value
    en = en_template.format(**values)
    ru = ru_template.format(**values)
    if level in ("A2", "B1", "B2") and not en.endswith("?") and random.random() < {"A2":0.25,"B1":0.4,"B2":0.55}[level]:
        additions = {
            "A2": (" because I want to improve my skills.", " потому что я хочу улучшить свои навыки."),
            "B1": (" although I do not have much experience.", " хотя у меня не так много опыта."),
            "B2": (" so that we can complete the task on time.", " чтобы мы могли закончить задание вовремя.")
        }
        extra = additions[level]
        en += extra[0]
        ru += extra[1]
    history.append(en_template)
    st.session_state[history_key] = history[-min(12, len(template_pool)):]
    return {"en":en, "ru":ru, "grammar":grammar}

def _speak(text, key, label="🔊 Слушать"):
    import json
    spoken = json.dumps(text)
    html = f"""
    <button id="{key}" style="border:1px solid #cbd5e1;border-radius:9px;padding:8px 13px;background:#eff6ff;color:#1e3a8a;font-weight:600;cursor:pointer">{label}</button>
    <script>
    document.getElementById("{key}").addEventListener("click", function() {{
      if (!window.speechSynthesis) {{ this.textContent = "Озвучка недоступна"; return; }}
      window.speechSynthesis.cancel();
      const utterance = new SpeechSynthesisUtterance({spoken});
      utterance.lang = "en-GB";
      utterance.rate = 0.86;
      window.speechSynthesis.speak(utterance);
    }});
    </script>
    """
    components.html(html, height=48)

def _grammar_explanation(sentence):
    en = sentence["en"].strip()
    ru = sentence["ru"].strip()
    low = en.casefold()
    st.markdown("#### 1. Общий смысл")
    st.write(f"**Английский:** {en}")
    st.write(f"**По-русски:** {ru}")
    st.markdown("#### 2. Разберём предложение по частям")

    # Для каждого слова объясняем его роль именно в этом предложении.
    known = {
        "what": "что — вопросительное слово. С него начинаем вопрос, когда хотим узнать, что именно человек делает или любит.",
        "do": "вспомогательное слово. Оно помогает задать вопрос в настоящем времени. Здесь do не переводится как отдельное действие.",
        "does": "вспомогательное слово для вопроса о he / she / it. После does основной глагол идёт без -s.",
        "you": "ты / вы — человек, к которому обращаются.",
        "i": "я — человек, который говорит о себе.",
        "we": "мы — говорящий вместе с другими людьми.",
        "they": "они — несколько людей или предметов.",
        "he": "он — один мужчина или мальчик.",
        "she": "она — одна женщина или девочка.",
        "it": "это / он / она — обычно о предмете или животном.",
        "like": "нравиться / любить. Это главное действие в этой части предложения.",
        "doing": "делать. Форма с -ing стоит после like: конструкция like doing означает «нравится что-то делать».",
        "in": "в. Здесь связывает занятие со временем: in your free time — в твоё свободное время.",
        "your": "твой / ваша. Показывает, что свободное время принадлежит собеседнику.",
        "free": "свободный. Вместе с time образует выражение free time — свободное время.",
        "time": "время. В выражении free time означает свободное время.",
        "is": "форма глагола be. Используется с he / she / it или одним предметом.",
        "am": "форма глагола be, которая используется только с I.",
        "are": "форма глагола be. Используется с you / we / they и несколькими предметами.",
        "my": "мой / моя / мои. Показывает, кому что-то принадлежит.",
        "a": "артикль перед одним исчисляемым предметом, когда мы говорим о нём не как о конкретном, уже известном предмете.",
        "the": "артикль перед конкретным или уже известным предметом.",
        "can": "могу / умею. После can следующий глагол ставится в обычной начальной форме: can drive, can work.",
        "have": "иметь / у меня есть. В конструкции I have говорим о том, что у нас есть.",
        "has": "форма have для he / she / it.",
        "from": "из / откуда. Показывает происхождение или место, откуда человек.",
        "where": "где / куда / откуда — вопросительное слово о месте.",
        "how": "как. В сочетании how old спрашиваем возраст: сколько лет.",
        "old": "лет / старый. В вопросе how old спрашиваем, сколько человеку лет.",
        "are": "форма be; с you используется are.",
        "why": "почему — спрашивает о причине.",
        "because": "потому что — вводит причину.",
        "to": "частица перед глаголом в начальной форме: want to learn — хотеть учиться.",
        "want": "хотеть. После want часто ставим to и действие: want to work.",
        "work": "работать / работа — значение зависит от места в предложении.",
        "look": "смотреть; вместе с for выражение look for означает «искать».",
        "for": "для; но в look for это часть выражения «искать».",
        "will": "помогает говорить о будущем. После will глагол идёт без окончания.",
        "should": "следует / нужно. После should глагол идёт без to и без окончания.",
        "could": "могли бы. Часто используется, чтобы вежливо попросить о чём-то.",
        "would": "вспомогательная форма для вежливых желаний и просьб; would like — хотел(а) бы."
    }

    # Особый подробный разбор частого вопроса о свободном времени.
    if low == "what do you like doing in your free time?":
        parts = [
            ("What", "что", "Вопросительное слово. Оно стоит в самом начале, потому что мы хотим узнать, ЧТО именно нравится делать."),
            ("do", "не переводится отдельно", "Вспомогательное слово для вопроса в настоящем времени. Оно показывает форму вопроса. Не путай его с do = «делать» в других предложениях."),
            ("you", "ты / вы", "Тот, кому задают вопрос."),
            ("like", "нравится", "Главный глагол вопроса: спрашиваем о том, что человеку нравится."),
            ("doing", "делать", "После like здесь используется глагол с окончанием -ing. Like doing = нравится делать что-либо."),
            ("in", "в", "Предлог места/времени. В выражении in your free time переводится «в свободное время»."),
            ("your", "твоё", "Показывает, чьё это свободное время."),
            ("free", "свободное", "Вместе со словом time образует выражение free time."),
            ("time", "время", "Вместе free time = свободное время.")
        ]
        for word, meaning, explanation in parts:
            st.markdown(f"**{word}** — {meaning}")
            st.write(explanation)
        st.markdown("#### 3. Как устроен вопрос")
        st.code("What + do + you + like + doing + in your free time?")
        st.write("Сначала ставим What (что), затем do (помощник для вопроса), потом you (ты), затем like (нравится), после него doing (делать), а в конце добавляем уточнение in your free time (в свободное время).")
        st.markdown("#### 4. Важное правило")
        st.write("В обычном утверждении говорим: You like doing something — Тебе нравится что-то делать. Чтобы задать вопрос, выносим do перед you: Do you like doing something? Если спрашиваем «что именно», добавляем What в самое начало: What do you like doing?")
        st.markdown("#### 5. Пример ответа")
        st.write("I like watching films in my free time. — В свободное время мне нравится смотреть фильмы.")
        st.write("I like + действие с -ing: like reading, like walking, like learning English.")
        return

    # Универсальный разбор: значение каждого слова и простая роль.
    tokens = re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[0-9]+|[^\\w\\s]", en)
    for token in tokens:
        key = token.casefold()
        if re.fullmatch(r"[A-Za-z]+(?:['’][A-Za-z]+)?", token):
            meaning = known.get(key)
            if meaning:
                st.markdown(f"**{token}** — {meaning}")
            else:
                translation = WORD_TRANSLATIONS.get(key)
                if translation:
                    st.markdown(f"**{token}** — {translation}. Это слово добавляет смысл: посмотри, какую роль оно играет в переводе.")
                else:
                    st.markdown(f"**{token}** — слово из предложения. Посмотри на общий перевод выше и определи его значение по контексту.")
        elif token in "?!.,;:":
            st.caption(f"Знак **{token}** показывает интонацию и завершение мысли.")

    st.markdown("#### 3. Как построено предложение")
    if low.startswith("what do "):
        st.write("Это вопрос в настоящем времени. Схема: вопросительное слово + do + человек + основной глагол + остальные слова. Do помогает задать вопрос, а основной глагол после do не получает окончание -s.")
    elif low.startswith("do ") or low.startswith("does "):
        st.write("Это вопрос в настоящем времени. В начале стоит do или does, затем человек, затем действие. После does основной глагол используется без -s.")
    elif low.startswith("what is ") or low.startswith("where is ") or low.startswith("how are ") or low.startswith("are ") or low.startswith("is "):
        st.write("Это вопрос с глаголом be (am / is / are). В таком вопросе am / is / are ставится перед человеком или предметом.")
    elif " can " in " " + low or low.startswith("can "):
        st.write("Здесь используется can (могу / умею). После can всегда ставим глагол в обычной форме: can drive, can work, can speak. Не добавляем to и -s.")
    elif low.startswith("i am ") or low.startswith("my ") or low.startswith("i have ") or low.startswith("there are "):
        st.write("Это утвердительное предложение: сначала говорим, о ком или о чём речь, затем сообщаем информацию. В английском обычно нужен порядок «кто? + действие/состояние + остальная часть».")
    else:
        st.write(sentence.get("grammar", "Сначала назови, о ком говорится, затем найди действие и остальные важные слова."))

    st.markdown("#### 4. Главное, что нужно запомнить")
    st.write("Не пытайся переводить английское предложение слово за словом в русском порядке. Запоминай порядок слов и роль каждого слова. Затем прочитай английское предложение вслух и попробуй составить похожий пример.")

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
        normalize = lambda value: " ".join(re.findall(r"[a-z0-9']+", value.casefold()))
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
    modes = ["Собираю предложение из слов", "Перевожу самостоятельно", "Понимаю вопрос", "Сам задаю вопрос", "Отвечаю своими словами"]
    mode = st.radio("Режим тренировки", modes, horizontal=True, key="unified_mode")
    st.divider()

    with st.expander("⭐ Мои предложения — избранное", expanded=False):
        _render_personal_sentence_favorites()

    state = f"unified_{situation}_{subtopic}_{level}"
    if state not in st.session_state:
        st.session_state[state] = _make_sentence(situation, level)
    current = st.session_state[state]
    study_sentence = current
    note_mode = mode
    st.markdown(f"### {situation} · {subtopic}")
    st.caption(f"Уровень {level} · {mode}")

    if mode == "Собираю предложение из слов":
        with st.container(key="sentence_prompt_sticky"):
            st.markdown("#### 🇷🇺 Переведи предложение на английский")
            st.markdown(f"### {current['ru']}")
        tokens = re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[0-9]+|[^\w\s]", current["en"])
        order_key, picked_key = state+"_order", state+"_picked"
        if order_key not in st.session_state or st.session_state.get(order_key+"_source") != current["en"]:
            order = list(range(len(tokens)))
            random.shuffle(order)
            st.session_state[order_key] = order
            st.session_state[picked_key] = []
            st.session_state[order_key+"_source"] = current["en"]
            st.session_state.pop(state+"_feedback", None)
        picked = st.session_state[picked_key]
        st.write("**Твоя сборка:**")
        st.info(" ".join(tokens[i] for i in picked) if picked else "Нажимай на английские слова в правильном порядке.")
        with st.container(key="sentence_word_bank"):
            cols = st.columns(3)
            for pos, token_id in enumerate(st.session_state[order_key]):
                if token_id not in picked and cols[pos%3].button(tokens[token_id], key=f"{state}_word_{token_id}", use_container_width=True):
                    st.session_state[picked_key].append(token_id)
                    st.rerun()
        a,b,c = st.columns(3)
        if a.button("Отменить", key=state+"_undo", disabled=not picked):
            st.session_state[picked_key] = picked[:-1]
            st.rerun()
        if b.button("Очистить", key=state+"_clear"):
            st.session_state[picked_key] = []
            st.rerun()
        if c.button("Проверить", type="primary", key=state+"_check"):
            assembled = " ".join(tokens[i] for i in picked)
            norm = lambda value: " ".join(re.findall(r"[a-z0-9']+", value.casefold()))
            ok = norm(assembled) == norm(current["en"])
            st.session_state[state+"_feedback"] = (ok, assembled)
            if save_result: save_result(current["en"], f"situation:{situation}:{level}:builder", assembled, ok)
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute("INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                    (situation,subtopic,level,"Сборка",current["ru"],current["en"],assembled,int(ok)))
        feedback = st.session_state.get(state+"_feedback")
        if feedback:
            if feedback[0]: st.success("Правильно! Ты собрал предложение.")
            else: st.error("Пока неверно. Правильный вариант: " + current["en"])
            _speak(current["en"], "tts_builder")
    elif mode in ("Понимаю вопрос", "Сам задаю вопрос", "Отвечаю своими словами"):
        questions = [item for item in config["items"] if item[0].strip().endswith("?")]
        if not questions:
            st.info("В этой ситуации пока нет готовых вопросов. Выбери другой режим или ситуацию.")
        else:
            qkey = state + "_question"
            if qkey not in st.session_state:
                st.session_state[qkey] = random.choice(questions)
            q_en, q_ru, q_grammar, _ = st.session_state[qkey]
            study_sentence = {"en": q_en, "ru": q_ru, "grammar": q_grammar}
            if mode == "Понимаю вопрос":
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
                st.write("Напиши свой ответ на английском. Можно ответить по-своему.")
                expected = None
                input_label = "Твой ответ на английском"
            typed = st.text_input(input_label, key=state+"_question_input")
            if st.button("Проверить", type="primary", key=state+"_question_check"):
                if mode == "Отвечаю своими словами":
                    ok = bool(typed.strip())
                else:
                    norm = lambda value: " ".join(re.findall(r"[a-zа-яё0-9]+", value.casefold()))
                    ok = bool(typed.strip()) and norm(typed) == norm(expected)
                st.session_state[state+"_question_feedback"] = (ok, expected)
                if save_result and typed.strip():
                    save_result(expected or q_en, f"situation:{situation}:{level}:question_practice", typed, ok)
                with sqlite3.connect(DB_PATH) as conn:
                    conn.execute("INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                        (situation,subtopic,level,mode,q_en,expected or "Свободный ответ",typed,int(ok)))
            feedback = st.session_state.get(state+"_question_feedback")
            if feedback:
                if mode == "Отвечаю своими словами":
                    if feedback[0]:
                        st.success("Ответ записан. Старайся отвечать полной фразой.")
                        _speak(typed, "tts_user_answer")
                    else:
                        st.warning("Напиши хотя бы короткий ответ.")
                elif feedback[0]:
                    st.success("Правильно!")
                    _speak(q_en, "tts_question_correct")
                else:
                    st.error("Пока есть ошибка. Правильный вариант: " + str(feedback[1]))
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
            with sqlite3.connect(DB_PATH) as conn:
                conn.execute("INSERT INTO situation_trainer_attempts (situation,subtopic,level,mode,prompt,expected,user_answer,is_correct) VALUES (?,?,?,?,?,?,?,?)",
                    (situation,subtopic,level,"Самостоятельный перевод",current["ru"],current["en"],typed,int(ok)))
        feedback = st.session_state.get(state+"_typed_feedback")
        if feedback:
            if feedback[0]: st.success("Правильно! Ты самостоятельно перевёл предложение.")
            else: st.error("Пока есть ошибки. Правильный вариант: " + feedback[1])
            _speak(current["en"], "tts_translation")

    with st.expander("📚 Слова именно из этого задания"):
        vocabulary = _current_sentence_vocabulary(study_sentence["en"])
        st.caption("Здесь только те английские слова, из которых составлено текущее задание. Посмотри перевод, закрой словарь и попробуй собрать фразу по памяти.")
        for index, (english, russian) in enumerate(vocabulary, start=1):
            st.markdown(f"**{english}** — {russian}")
            _speak(english, "tts_current_vocab_"+str(index), "🔊 Прослушать слово")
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

    if st.button("Следующее новое предложение →", type="primary", key=state+"_next"):
        st.session_state[state] = _make_sentence(situation, level)
        for suffix in ["_order","_picked","_feedback","_typed_feedback","_typed","_question","_question_input","_question_feedback"]:
            st.session_state.pop(state+suffix, None)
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
