"""Reference lesson data for the MY ENGLISH curriculum.

Vocabulary is taught before the grammar explanation. Each entry contains:
category, English, pronunciation, Russian, example, example translation.
"""

TO_BE_VOCABULARY = [
    ("Существительные", "name", "/neɪm/", "имя", "My name is Alex.", "Меня зовут Алекс."),
    ("Существительные", "age", "/eɪdʒ/", "возраст", "My age is thirty-seven.", "Мне тридцать семь лет."),
    ("Существительные", "country", "/ˈkʌntri/", "страна", "Uzbekistan is my country.", "Узбекистан — моя страна."),
    ("Существительные", "city", "/ˈsɪti/", "город", "I am from Chirchik city.", "Я из города Чирчик."),
    ("Существительные", "job", "/dʒɒb/", "работа; должность", "My job is interesting.", "Моя работа интересная."),
    ("Существительные", "driver", "/ˈdraɪvə(r)/", "водитель", "I am a taxi driver.", "Я водитель такси."),
    ("Существительные", "teacher", "/ˈtiːtʃə(r)/", "учитель", "My wife is a teacher.", "Моя жена — учитель."),
    ("Существительные", "family", "/ˈfæməli/", "семья", "My family is important to me.", "Моя семья важна для меня."),
    ("Существительные", "friend", "/frend/", "друг", "He is my friend.", "Он мой друг."),
    ("Существительные", "colleague", "/ˈkɒliːɡ/", "коллега", "She is my colleague.", "Она моя коллега."),
    ("Глаголы", "be", "/biː/", "быть; являться", "I want to be ready.", "Я хочу быть готовым."),
    ("Глаголы", "live", "/lɪv/", "жить", "I live in Uzbekistan.", "Я живу в Узбекистане."),
    ("Глаголы", "work", "/wɜːk/", "работать", "I am at work.", "Я на работе."),
    ("Глаголы", "study", "/ˈstʌdi/", "учиться; изучать", "I am ready to study English.", "Я готов изучать английский."),
    ("Глаголы", "learn", "/lɜːn/", "учить; изучать", "English is important for me to learn.", "Английский важен для меня."),
    ("Глаголы", "feel", "/fiːl/", "чувствовать себя", "I feel happy today.", "Сегодня я чувствую себя счастливым."),
    ("Глаголы", "know", "/nəʊ/", "знать", "I know this person.", "Я знаю этого человека."),
    ("Глаголы", "meet", "/miːt/", "встречать; знакомиться", "Nice to meet you.", "Приятно познакомиться."),
    ("Прилагательные", "happy", "/ˈhæpi/", "счастливый", "We are happy.", "Мы счастливы."),
    ("Прилагательные", "tired", "/ˈtaɪəd/", "уставший", "I am tired today.", "Сегодня я устал."),
    ("Прилагательные", "busy", "/ˈbɪzi/", "занятый", "She is busy now.", "Она сейчас занята."),
    ("Прилагательные", "ready", "/ˈredi/", "готовый", "Are you ready?", "Ты готов?"),
    ("Прилагательные", "friendly", "/ˈfrendli/", "дружелюбный", "They are friendly people.", "Они дружелюбные люди."),
    ("Прилагательные", "married", "/ˈmærid/", "женатый; замужняя", "I am married.", "Я женат."),
    ("Прилагательные", "single", "/ˈsɪŋɡl/", "неженатый; незамужняя", "He is single.", "Он не женат."),
    ("Прилагательные", "available", "/əˈveɪləbl/", "свободный; доступный", "I am available tomorrow.", "Завтра я свободен."),
    ("Наречия", "today", "/təˈdeɪ/", "сегодня", "I am busy today.", "Сегодня я занят."),
    ("Наречия", "now", "/naʊ/", "сейчас", "She is at home now.", "Она сейчас дома."),
    ("Наречия", "here", "/hɪə(r)/", "здесь", "We are here.", "Мы здесь."),
    ("Наречия", "also", "/ˈɔːlsəʊ/", "также", "I am also a student.", "Я также студент."),
    ("Служебные слова", "from", "/frɒm/", "из; от", "I am from Uzbekistan.", "Я из Узбекистана."),
    ("Служебные слова", "at", "/æt/", "в; на (местонахождение)", "He is at work.", "Он на работе."),
    ("Служебные слова", "with", "/wɪð/", "с", "I am with my family.", "Я со своей семьёй."),
    ("Полезные выражения", "Nice to meet you.", "/naɪs tə miːt juː/", "Приятно познакомиться.", "Nice to meet you, John.", "Приятно познакомиться, Джон."),
    ("Полезные выражения", "How are you?", "/haʊ ɑː juː/", "Как дела?", "Hello! How are you?", "Привет! Как дела?"),
    ("Полезные выражения", "I am doing well.", "/aɪ əm ˈduːɪŋ wel/", "У меня всё хорошо.", "I am doing well, thank you.", "У меня всё хорошо, спасибо."),
    ("Фразовые глаголы", "get along with", "/ɡet əˈlɒŋ wɪð/", "ладить с кем-либо", "I get along with my colleagues.", "Я лажу со своими коллегами."),
    ("Фразовые глаголы", "be from", "/biː frɒm/", "быть родом из", "I am from Chirchik.", "Я родом из Чирчика."),
]

TO_BE_SPEAKING_PROMPTS = [
    ("Представься: назови своё имя и страну.", "My name is ___. I am from Uzbekistan."),
    ("Скажи, в каком городе ты живёшь.", "I am from Chirchik. / I live in Chirchik."),
    ("Расскажи о своей работе.", "I am a taxi driver. I also make videos."),
    ("Расскажи, кем работает член твоей семьи.", "My wife is a teacher."),
    ("Опиши своё состояние сегодня двумя предложениями.", "I am ___. I am not ___."),
    ("Составь три вопроса новому знакомому: имя, город, работа.", "What is your name? Where are you from? Are you a driver?"),
]
