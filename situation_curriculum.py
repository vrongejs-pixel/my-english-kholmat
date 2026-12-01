"""Reviewed A1/A2 lesson content for MY ENGLISH.
Records are explicit and keyed by situation + subtopic + CEFR level.
Do not generate or substitute content across keys.
"""
import random

# Fields: subtopic, prompt_ru, model_en, grammar_ru, question_en, question_ru, question_note
CURRICULUM = {
    ("О себе", "Знакомство и общая информация", "A1"): [
        ("Скажи, как тебя зовут.", "My name is Alex.", "My name is — устойчивый способ назвать своё имя. My = мой, name = имя, is = есть; дословно «моё имя — Алекс».", "What is your name?", "Как тебя зовут?", "What — что; your — твой; name — имя. Вопрос начинается с What is."),
        ("Представься и скажи, откуда ты.", "Hello, I'm Alex. I'm from Uzbekistan.", "I'm — короткая форма I am. From означает «из». После from называем страну или город.", "Where are you from?", "Откуда ты?", "Where — откуда/где; are you — ты; from — из.")
    ],
    ("О себе", "Возраст", "A1"): [
        ("Скажи, сколько тебе лет.", "I'm thirty-seven years old.", "В английском возраст выражают через be: I am ... years old. Не говорим I have 37 years.", "How old are you?", "Сколько тебе лет?", "How old — сколько лет; are you — ты есть. В английском это обычная конструкция возраста.")
    ],
    ("О себе", "Страна и город", "A1"): [
        ("Скажи, где ты живёшь.", "I live in Chirchiq, Uzbekistan.", "I live — я живу. Перед названием города и страны в таком выражении ставим in.", "Where do you live?", "Где ты живёшь?", "Where — где; do помогает задать вопрос; live — жить.")
    ],
    ("О себе", "Моя семья", "A1"): [
        ("Расскажи, что у тебя есть дети.", "I have two sons and a daughter.", "I have означает «у меня есть». После have называем людей или предметы.", "Do you have children?", "У тебя есть дети?", "Do помогает задать вопрос. После do используем have, а не has.")
    ],
    ("О себе", "Внешность и цвет глаз", "A1"): [
        ("Скажи, какого цвета у тебя глаза.", "I have brown eyes.", "I have — у меня есть. Brown стоит перед eyes, потому что в английском признак обычно ставится перед предметом.", "What colour are your eyes?", "Какого цвета у тебя глаза?", "What colour — какого цвета; are — форма be для множественного числа eyes.")
    ],
    ("О себе", "Части тела", "A1"): [
        ("Скажи, что после долгой поездки у тебя устают руки.", "My hands get tired after a long drive.", "My hands — мои руки. Get tired означает «уставать». After показывает, после какого действия это происходит.", "Do your hands get tired after driving?", "У тебя устают руки после вождения?", "Do помогает задать вопрос в Present Simple; после do используем get, а не gets.")
    ],
    ("О себе", "Навыки и умения", "A1"): [
        ("Скажи, что ты умеешь водить машину.", "I can drive a car.", "Can означает «могу/умею». После can глагол всегда остаётся в простой форме: can drive, не can drives.", "Can you drive a car?", "Ты умеешь водить машину?", "Can ставится в начало вопроса; после you идёт drive.")
    ],
    ("О себе", "Профессия и опыт", "A1"): [
        ("Скажи, что ты работаешь водителем такси.", "I work as a taxi driver.", "I work — я работаю. Work as означает «работать кем-то». Перед профессией в единственном числе обычно нужен a.", "What do you do?", "Кем ты работаешь? / Чем занимаешься?", "What do you do? — устойчивый вопрос о работе или занятии.")
    ],
    ("О себе", "Языки", "A1"): [
        ("Скажи, что ты говоришь на узбекском и русском.", "I speak Uzbek and Russian.", "I speak — я говорю. Названия языков пишутся с большой буквы. Перед названием языка обычно не нужен the.", "What languages do you speak?", "На каких языках ты говоришь?", "What languages — какие языки; do помогает задать вопрос; speak не меняется.")
    ],
    ("О себе", "Интересы", "A1"): [
        ("Скажи, что тебе нравится делать видео.", "I like making videos.", "После like можно поставить действие с окончанием -ing: like making — нравится делать.", "What do you like doing?", "Что тебе нравится делать?", "What — что; do помогает задать вопрос; like doing — нравится делать.")
    ],
    ("О себе", "Характер", "A1"): [
        ("Скажи, что ты спокойный и дружелюбный человек.", "I am calm and friendly.", "После I используем am. Calm и friendly — прилагательные, они описывают человека.", "Are you a friendly person?", "Ты дружелюбный человек?", "Are ставится перед you в вопросе; a person — один человек.")
    ],
    ("О себе", "Планы и цели", "A1"): [
        ("Скажи, что ты хочешь улучшить свой английский.", "I want to improve my English.", "Want to означает «хотеть». После want часто ставим to + глагол: want to improve.", "Why are you learning English?", "Почему ты учишь английский?", "Why — почему; are learning — учишь сейчас/в этот период.")
    ],
    ("О себе", "Знакомство и общая информация", "A2"): [
        ("Представься и добавь немного информации о себе.", "I'm Alex, and I live in Uzbekistan with my family.", "And соединяет две мысли. With означает «с». Present Simple описывает обычную ситуацию или факт.", "Could you tell me a little about yourself?", "Не мог бы ты немного рассказать о себе?", "Could you — вежливая просьба; tell me about — рассказать мне о.")
    ],
    ("О себе", "Возраст", "A2"): [
        ("Скажи, что с возрастом ты стал ответственнее.", "As I've got older, I've become more responsible.", "As здесь означает «по мере того как». I've become — сокращение I have become: изменение, произошедшее со временем.", "How have you changed over the years?", "Как ты изменился за эти годы?", "Present Perfect спрашивает об изменениях от прошлого до настоящего.")
    ],
    ("О себе", "Страна и город", "A2"): [
        ("Опиши, что в твоём городе есть интересные места.", "There are several interesting places in my town.", "There are означает «есть/находятся» для нескольких предметов или мест. Several — несколько.", "What places would you recommend in your town?", "Какие места ты бы посоветовал в своём городе?", "Would recommend — вежливый способ дать рекомендацию.")
    ],
    ("О себе", "Моя семья", "A2"): [
        ("Расскажи, что вы обычно делаете вместе по выходным.", "We usually spend time together at weekends.", "Usually — обычно. Spend time together — проводить время вместе. At weekends — по выходным.", "What do you usually do with your family?", "Что вы обычно делаете с семьёй?", "Usually указывает на привычку; do помогает задать вопрос.")
    ],
    ("О себе", "Внешность и цвет глаз", "A2"): [
        ("Скажи, что ты похож на одного из родителей.", "I look a bit like my father, especially around the eyes.", "Look like означает «быть похожим». A bit — немного; especially — особенно.", "Who do you look like in your family?", "На кого ты похож в семье?", "Who — на кого; do помогает задать вопрос; look like — быть похожим.")
    ],
    ("О себе", "Части тела", "A2"): [
        ("Объясни, почему ты делаешь короткие перерывы во время долгой поездки.", "I take short breaks during long drives because sitting for hours makes me tired.", "Take a break — делать перерыв. Because вводит причину. Makes me tired — заставляет меня уставать.", "How often do you take a break when you drive?", "Как часто ты делаешь перерыв, когда водишь машину?", "How often спрашивает о частоте; when вводит ситуацию, в которой происходит действие.")
    ],
    ("О себе", "Навыки и умения", "A2"): [
        ("Скажи, что ты умеешь создавать видео и пользоваться компьютером.", "I can create videos and use a computer confidently.", "Can относится к обоим действиям: can create and use. Confidently — уверенно.", "Which skills would you like to improve?", "Какие навыки ты хотел бы улучшить?", "Would like to — хотел бы; после to ставим глагол.")
    ],
    ("О себе", "Профессия и опыт", "A2"): [
        ("Расскажи, что у тебя есть опыт вождения и создания видео.", "I have experience driving a taxi and making videos.", "Have experience doing something — иметь опыт в чём-либо. После experience часто используется форма -ing.", "What kind of work have you done?", "Какой работой ты занимался?", "Present Perfect спрашивает о рабочем опыте до настоящего времени.")
    ],
    ("О себе", "Языки", "A2"): [
        ("Объясни, что ты учишь английский, потому что хочешь работать за границей.", "I'm learning English because I'd like to work abroad.", "Because вводит причину. I'd like — сокращение I would like, «я хотел бы». Abroad — за границей.", "What do you find difficult about learning English?", "Что тебе кажется трудным в изучении английского?", "What do you find difficult — что ты считаешь трудным.")
    ],
    ("О себе", "Интересы", "A2"): [
        ("Расскажи, почему тебе нравится создавать видео.", "I enjoy making videos because I can share useful ideas with people.", "Enjoy + действие с -ing. Because объясняет причину; share — делиться.", "What do you enjoy doing in your free time?", "Чем тебе нравится заниматься в свободное время?", "Enjoy doing — получать удовольствие от занятия.")
    ],
    ("О себе", "Характер", "A2"): [
        ("Скажи, что ты стараешься быть терпеливым, когда учишься.", "I try to be patient when I'm learning something new.", "Try to be — стараться быть. When вводит момент или ситуацию: когда я учусь.", "How would your friends describe you?", "Как бы друзья описали тебя?", "Would describe — условная вежливая форма вопроса.")
    ],
    ("О себе", "Планы и цели", "A2"): [
        ("Расскажи, что в следующем году ты хочешь говорить увереннее.", "I'm going to practise more so that I can speak more confidently next year.", "Going to выражает план. So that означает «чтобы» и вводит цель.", "What are you going to do to improve your English?", "Что ты собираешься делать, чтобы улучшить английский?", "Are you going to — вопрос о планах.")
    ],
    ("Собеседование", "Знакомство", "A1"): [
        ("Поздоровайся и представься работодателю.", "Hello, my name is Alex. Nice to meet you.", "My name is — меня зовут. Nice to meet you — приятно познакомиться.", "What is your name?", "Как вас зовут?", "Вежливое обращение на собеседовании: What is your name?")
    ],
    ("Собеседование", "Рассказ о себе", "A1"): [
        ("Скажи работодателю, что ты живёшь в Узбекистане.", "I live in Uzbekistan with my family.", "I live — я живу; in перед названием страны; with — с.", "Where do you live?", "Где вы живёте?", "Where — где; do помогает задать вопрос.")
    ],
    ("Собеседование", "Опыт работы", "A1"): [
        ("Скажи, что ты работал водителем.", "I worked as a driver.", "Worked — прошедшая форма work. Используем её, когда говорим о завершённом периоде работы.", "What was your previous job?", "Какая у вас была предыдущая работа?", "Was — прошедшая форма is для вопроса о прошлом.")
    ],
    ("Собеседование", "Навыки", "A1"): [
        ("Скажи, что ты умеешь работать с компьютером.", "I can use a computer.", "Can + простая форма глагола: can use. После can не добавляем -s и не ставим to.", "Can you use a computer?", "Вы умеете пользоваться компьютером?", "Can ставится в начало вопроса.")
    ],
    ("Собеседование", "Вопросы работодателю", "A1"): [
        ("Спроси, во сколько начинается работа.", "What time does the work start?", "What time — во сколько. Does используется с work (it); после does глагол start без -s.", "What would you like to know about the job?", "Что вы хотели бы узнать о работе?", "Вопрос о времени начала рабочего дня.")
    ],
    ("Собеседование", "Знакомство", "A2"): [
        ("Поздоровайся и поблагодари за приглашение на собеседование.", "Hello, thank you for inviting me to the interview. It's nice to meet you.", "Thank you for + действие с -ing. Inviting me — пригласив меня. It's nice to meet you — приятно познакомиться.", "Have you been here before?", "Вы уже бывали здесь раньше?", "Present Perfect с before спрашивает об опыте до настоящего момента.")
    ],
    ("Собеседование", "Рассказ о себе", "A2"): [
        ("Кратко расскажи о своей работе и навыках.", "I make videos and also have experience as a taxi driver.", "Also означает «также». Have experience as — иметь опыт работы кем-то.", "Could you tell me about your background?", "Не могли бы вы рассказать о своём опыте и подготовке?", "Could you tell me about — вежливая просьба рассказать.")
    ],
    ("Собеседование", "Опыт работы", "A2"): [
        ("Объясни, чему тебя научила работа с разными людьми.", "Working as a taxi driver has taught me to communicate with different people.", "Working as — работа в качестве. Has taught — Present Perfect: опыт в прошлом повлиял на настоящее.", "What have you learned from your previous work?", "Чему вы научились на предыдущей работе?", "Have learned спрашивает о результате полученного опыта.")
    ],
    ("Собеседование", "Навыки", "A2"): [
        ("Скажи, что ты ответственный и быстро учишься.", "I'm responsible, and I learn new tasks quickly.", "Responsible — ответственный. Quickly — быстро; наречие описывает, как выполняется действие.", "What are your main strengths?", "Каковы ваши главные сильные стороны?", "Strengths — сильные стороны или качества.")
    ],
    ("Собеседование", "Вопросы работодателю", "A2"): [
        ("Вежливо спроси, какие обязанности будут у тебя на этой должности.", "Could you explain what my main responsibilities would be?", "Could you — вежливая просьба. What my responsibilities would be — косвенный вопрос: порядок слов как в обычном предложении.", "Could you tell me about the working hours?", "Не могли бы вы рассказать о рабочем времени?", "Could you tell me about — вежливая просьба.")
    ],

    ("На работе", "Общение с коллегами", "A1"): [
        ("Поздоровайся с коллегой и спроси, как у него дела.", "Hi, how are you today?", "Hi — обычное приветствие. How are you? — вопрос о самочувствии или делах. Для ответа можно сказать I'm fine, thanks.", "How is your first day going?", "Как проходит твой первый день?", "How is ... going? спрашивает, как проходит процесс.")
    ],
    ("На работе", "Общение с коллегами", "A2"): [
        ("Скажи коллеге, что ты закончил свою часть работы и можешь помочь.", "I've finished my part of the work, so I can help you now.", "I've finished — Present Perfect: работа уже закончена, результат важен сейчас. So означает «поэтому». Can help — могу помочь.", "Could you help me with this task?", "Не мог бы ты помочь мне с этим заданием?", "Could you — вежливая просьба; help me with — помочь мне с чем-либо.")
    ],
    ("Поиск работы", "Поиск вакансии", "A1"): [
        ("Скажи, что ты ищешь работу водителем.", "I'm looking for a job as a driver.", "I'm looking for — я ищу сейчас. После job as называем профессию: a driver — водитель.", "What kind of job are you looking for?", "Какую работу ты ищешь?", "What kind of — какого типа; are you looking for — ты ищешь.")
    ],
    ("Поиск работы", "Условия работы", "A2"): [
        ("Уточни, предоставляется ли обучение для новых сотрудников.", "Does the company provide training for new employees?", "Вопрос в Present Simple: Does + company + provide. После does глагол provide без -s. Training — обучение.", "Do you have any previous experience?", "У вас есть предыдущий опыт?", "Do you have — вопрос о наличии опыта.")
    ],
    ("В магазине", "Цена и оплата", "A1"): [
        ("Спроси, сколько стоит эта вещь.", "How much is this item?", "How much is ...? — стандартный вопрос о цене. This означает «этот/эта/это» рядом с говорящим.", "Can I pay in cash?", "Можно заплатить наличными?", "Can I — могу ли я; pay in cash — платить наличными.")
    ],
    ("В магазине", "Цена и оплата", "A2"): [
        ("Спроси, можно ли оплатить покупку картой или телефоном.", "Can I pay for this by card or with my phone?", "Pay for означает «платить за что-либо». By card — картой; with my phone — телефоном. В вопросе can ставится перед I.", "Would you like a receipt?", "Вам нужен чек?", "Would you like — вежливое предложение; a receipt — чек.")
    ],
    ("На улице", "Как найти дорогу", "A1"): [
        ("Спроси, как дойти до ближайшей автобусной остановки.", "How can I get to the nearest bus stop?", "How can I get to — как добраться до; nearest — ближайший.", "Hello. Can I help you find something?", "Здравствуйте. Вам помочь что-нибудь найти?", "How can I get to — как добраться до; nearest — ближайший.")
    ],
    ("На улице", "Ориентиры", "A2"): [
        ("Уточни у прохожего, находится ли банк рядом с супермаркетом, и попроси объяснить, как туда пройти.", "Is the bank near the supermarket? If so, could you tell me how to get there?", "Near означает «рядом». If so — «если да». Could you tell me — вежливая просьба; how to get there — как туда добраться.", "Could you tell me whether the bank is close to the supermarket?", "Не могли бы вы сказать, находится ли банк недалеко от супермаркета?", "Whether вводит косвенный вопрос «ли». После Could you tell me сохраняем прямой порядок слов: the bank is."),
    ],


    ("В ресторане", "Заказ еды", "A1"): [
        ("Вежливо попроси меню.", "Could I have the menu, please?", "Could I have ...? — вежливая просьба «можно мне ...?». Please делает просьбу мягче.", "Are you ready to order?", "Вы готовы сделать заказ?", "Are you ready — вы готовы; to order — сделать заказ.")
    ],
    ("В ресторане", "Заказ еды", "A2"): [
        ("Закажи блюдо и уточни, можно ли приготовить его без лука.", "I'd like the chicken, please. Could you make it without onions?", "I'd like — сокращение I would like, вежливое «я бы хотел». Could you make — не могли бы вы приготовить. Without — без.", "Would you like anything to drink?", "Хотите что-нибудь выпить?", "Would you like — вежливое предложение.")
    ],
    ("В аэропорту", "Регистрация", "A1"): [
        ("Скажи сотруднику, что хочешь зарегистрироваться на рейс.", "I'd like to check in for my flight, please.", "Check in — зарегистрироваться на рейс; flight — рейс.", "Good morning. Are you checking in for your flight?", "Доброе утро. Вы регистрируетесь на свой рейс?", "Check in — зарегистрироваться на рейс; flight — рейс.")
    ],
    ("В аэропорту", "Багаж", "A2"): [
        ("Спроси, где получить зарегистрированный багаж, и уточни номер ленты выдачи.", "Where can I collect my checked luggage? Could you also tell me which baggage carousel I should use?", "Checked luggage — зарегистрированный багаж. Could you also tell me — «не могли бы вы также сказать». Which baggage carousel — какая лента выдачи багажа.", "Has the baggage from my flight arrived yet?", "Багаж с моего рейса уже прибыл?", "Has ... arrived yet? — Present Perfect для вопроса о результате к настоящему моменту; yet — уже."),
    ],
    ("В гостинице", "Заселение", "A1"): [
        ("Скажи на стойке регистрации, что у тебя бронь.", "I have a reservation under the name Kholmat.", "Reservation — бронирование; under the name — на имя.", "Good evening. Do you have a reservation?", "Добрый вечер. У вас есть бронь?", "Reservation — бронирование; under the name — на имя.")
    ],
    ("В гостинице", "Услуги гостиницы", "A2"): [
        ("Уточни, бесплатный ли Wi-Fi в гостинице, и спроси пароль.", "Is Wi-Fi included in the room price? If it is, could you give me the password?", "Included in — включён в стоимость. If it is — если да. Could you give me — вежливая просьба.", "Would you like me to show you how to connect to the hotel Wi-Fi?", "Хотите, я покажу вам, как подключиться к Wi-Fi гостиницы?", "Would you like me to — вежливое предложение помощи; how to connect — как подключиться."),
    ],
    ("По телефону", "Попросить повторить", "A1"): [
        ("Попроси собеседника повторить медленнее.", "Could you say that again more slowly, please?", "Could you — вежливая просьба; more slowly — медленнее.", "Sorry, the line is not very clear. Can you hear me?", "Извините, связь не очень хорошая. Вы меня слышите?", "Could you — вежливая просьба; more slowly — медленнее.")
    ],
    ("По телефону", "Рабочий звонок", "A2"): [
        ("Ответь на рабочий звонок, назови компанию и предложи помощь звонящему.", "Good morning, you've reached Brightway Services. My name is Alex. How may I direct your call?", "You've reached — «вы дозвонились до». How may I — более формальный вариант How can I. Direct your call — соединить с нужным отделом.", "Could I speak to the person responsible for deliveries, please?", "Могу я поговорить с человеком, который отвечает за доставку?", "Responsible for — отвечающий за; Could I speak to — вежливая просьба поговорить."),
    ],
    ("У врача", "Описание самочувствия", "A1"): [
        ("Скажи врачу, что у тебя болит горло.", "I have a sore throat.", "Sore throat — боль в горле.", "What seems to be the problem?", "Что вас беспокоит?", "Sore throat — боль в горле.")
    ],
    ("У врача", "Запись на приём", "A2"): [
        ("Позвони в клинику, попроси записать тебя на завтра и уточни, есть ли свободное время утром.", "I'd like to make an appointment for tomorrow. Do you have any available times in the morning?", "Make an appointment — записаться на приём. Available times — свободное время для записи. In the morning — утром.", "What seems to be the problem, and how soon would you like to see a doctor?", "Что вас беспокоит и как скоро вы хотели бы попасть к врачу?", "Seems to be — кажется/представляется; would like to — вежливое выражение желания."),
    ],
    ("С семьёй", "Семейные планы", "A1"): [
        ("Скажи, что хотите провести выходные вместе.", "We want to spend the weekend together.", "Spend time — проводить время; together — вместе.", "What would you like to do this weekend?", "Что вы хотели бы сделать в эти выходные?", "Spend time — проводить время; together — вместе.")
    ],
    ("С семьёй", "Домашние дела", "A2"): [
        ("Попроси кого-нибудь помочь накрыть на стол, пока ты готовишь ужин.", "Could you help me set the table while I finish making dinner?", "Could you help me — вежливая просьба. While — пока/в то время как. Finish making — закончить готовить.", "Who is going to wash the dishes after dinner?", "Кто будет мыть посуду после ужина?", "Going to — план или ожидаемое действие; wash the dishes — мыть посуду."),
    ],
    ("Поиск квартиры", "Просмотр квартиры", "A1"): [
        ("Спроси, когда можно посмотреть квартиру.", "When can I come and view the apartment?", "View an apartment — осмотреть квартиру.", "Would you like to arrange a time to see the apartment?", "Вы хотели бы договориться о времени просмотра квартиры?", "View an apartment — осмотреть квартиру.")
    ],
    ("Поиск квартиры", "Цена аренды", "A2"): [
        ("Уточни ежемесячную стоимость аренды и спроси, включены ли коммунальные услуги.", "How much is the monthly rent, and are the utility bills included?", "Monthly rent — ежемесячная аренда. Utility bills — коммунальные счета. Included — включены в стоимость.", "Does the rent include heating and water?", "В стоимость аренды входят отопление и вода?", "Does ... include — вопрос в Present Simple; после does глагол include без окончания."),
    ],
    ("Учёба", "Вопрос учителю", "A1"): [
        ("Спроси учителя, как произносится новое слово.", "How do you pronounce this word?", "Pronounce — произносить.", "What would you like to know about this word?", "Что ты хотел бы узнать об этом слове?", "Pronounce — произносить.")
    ],
    ("Учёба", "Домашнее задание", "A2"): [
        ("Скажи учителю, что закончил домашнее задание, но хочешь проверить один ответ.", "I've finished the homework, but I'd like to check one of my answers before I hand it in.", "I've finished — Present Perfect: результат важен сейчас. But — но. Hand it in — сдать работу.", "Have you checked your answers carefully?", "Ты внимательно проверил свои ответы?", "Have you checked — Present Perfect о действии, результат которого важен сейчас; carefully — внимательно."),
    ],
    ("В банке", "Открытие счёта", "A1"): [
        ("Скажи сотруднику, что хочешь открыть банковский счёт.", "I'd like to open a bank account, please.", "I'd like to open — я хотел бы открыть.", "Hello. How can I help you today?", "Здравствуйте. Чем я могу вам сегодня помочь?", "I'd like to open — я хотел бы открыть.")
    ],
    ("В банке", "Карта", "A2"): [
        ("Уточни, можно ли получить банковскую карту сегодня, и сколько времени занимает её выпуск.", "Would I be able to collect my bank card today, or does it usually take a few working days?", "Would I be able to — вежливо спросить о возможности. Usually — обычно. Working days — рабочие дни.", "Have you received a text message saying your card is ready?", "Вы получили SMS о том, что ваша карта готова?", "Have you received — Present Perfect; saying your card is ready — сообщение о готовности карты."),
    ],


    ("На транспорте", "Автобус и остановка", "A1"): [
        ("Спроси, останавливается ли этот автобус возле центра.", "Does this bus stop near the city centre?", "Does this bus stop — останавливается ли этот автобус.", "Where are you going?", "Куда вы направляетесь?", "Does this bus stop — останавливается ли этот автобус.")
    ],
    ("На транспорте", "Маршрут", "A2"): [
        ("Спроси, какой автобус идёт до вокзала, и уточни, где лучше выйти.", "Which bus goes to the station, and where should I get off?", "Which bus goes — какой автобус идёт. Should I — следует ли мне. Get off — выходить из транспорта.", "Are you going to the train station, or do you need to get to the bus station?", "Вы направляетесь на железнодорожный вокзал или вам нужно на автовокзал?", "Are you going to — вопрос о направлении; train station и bus station — разные виды вокзалов."),
    ],
    ("С другом", "Приглашение", "A1"): [
        ("Пригласи друга выпить кофе завтра.", "Would you like to have coffee with me tomorrow?", "Would you like to — хочешь ли ты; have coffee — выпить кофе.", "Are you free tomorrow?", "Ты свободен завтра?", "Would you like to — хочешь ли ты; have coffee — выпить кофе.")
    ],
    ("С другом", "Повседневный разговор", "A2"): [
        ("Спроси друга, как прошёл его день, и поинтересуйся, что интересного произошло.", "How has your day been so far? Have you done anything interesting?", "How has ... been — Present Perfect о том, как проходит день до настоящего момента. So far — пока что. Have you done — вопрос о недавнем опыте.", "Was it a busy day at work?", "На работе сегодня был напряжённый день?", "Was — Past Simple для завершённого дня или периода; busy — насыщенный, напряжённый."),
    ],
    ("На прогулке", "Погода", "A1"): [
        ("Скажи, что сегодня холодно и ветрено.", "It's cold and windy today.", "It's — it is; windy — ветрено.", "What do you think about the weather today?", "Что ты думаешь о сегодняшней погоде?", "It's — it is; windy — ветрено.")
    ],
    ("На прогулке", "Планы на прогулку", "A2"): [
        ("Предложи прогуляться в парке после обеда и уточни, сколько времени у друга есть.", "Shall we go for a walk in the park after lunch? We could stay for about an hour if you have time.", "Shall we — предложение. Could — возможность. For about an hour — примерно на час. If you have time — если у тебя есть время.", "Which route would you prefer to take through the park?", "По какому маршруту ты предпочёл бы пройти через парк?", "Would prefer — предпочёл бы; route — маршрут."),
    ],
    ("Знакомство", "Первое знакомство", "A1"): [
        ("Поздоровайся и представься новому знакомому.", "Hi, I'm Kholmat. Nice to meet you.", "Nice to meet you — приятно познакомиться.", "Hi, I'm Kholmat?", "Поздоровайся и представься новому знакомому?", "Nice to meet you — приятно познакомиться.")
    ],
    ("Знакомство", "Работа и интересы", "A2"): [
        ("Расскажи новому знакомому о своей работе и объясни, почему тебе нравится создавать видео.", "I work as a taxi driver, and I also create videos because I enjoy sharing interesting stories.", "Work as — работать кем-то. Also — также. Because вводит причину. Enjoy + -ing: enjoy sharing.", "What kind of videos do you usually make?", "Какие видео ты обычно создаёшь?", "What kind of — какого типа; usually указывает на привычное действие."),
    ],
    ("На стройке", "Безопасность", "A1"): [
        ("Скажи, что нужно надеть защитный шлем.", "I need to wear a hard hat.", "Need to — нужно; hard hat — защитная каска.", "Are you ready to start work?", "Ты готов начать работу?", "Need to — нужно; hard hat — защитная каска.")
    ],
    ("На стройке", "Задания", "A2"): [
        ("Уточни у прораба, какую часть стены нужно покрасить, и спроси, какой цвет использовать.", "Could you show me which section of the wall needs painting and tell me what colour I should use?", "Could you show me — вежливая просьба. Which section — какая часть. Needs painting — нуждается в покраске.", "Have you finished preparing the surface, or do you need more time?", "Ты закончил подготавливать поверхность или тебе нужно ещё время?", "Have you finished — Present Perfect; preparing — после finish используется -ing."),
    ],
    ("Покупка одежды", "Размер", "A1"): [
        ("Спроси, есть ли эта рубашка в большем размере.", "Do you have this shirt in a larger size?", "Do you have — есть ли у вас. Larger — сравнительная форма от large, «больше». In a larger size — в большем размере.", "What size do you need?", "Какой размер вам нужен?", "What size — какой размер; do you need — вам нужен.")
    ],
    ("Покупка одежды", "Примерка", "A2"): [
        ("Спроси, где примерочная, и уточни, можно ли взять туда два размера.", "Could you tell me where the fitting rooms are? I'd like to try this jacket in two different sizes.", "Could you tell me — вежливая просьба. Fitting rooms — примерочные. Try on — примерить; sizes — размеры.", "Would you like to try it on before you decide?", "Хотите примерить это, прежде чем решите?", "Would you like to — вежливое предложение; before you decide — прежде чем решите."),
    ],
    ("На работе", "Разговор с начальником", "A1"): [
        ("Скажи начальнику, что хочешь уточнить сегодняшнее задание.", "I'd like to check what I should do first.", "I'd like to — вежливое «я хотел бы». What I should do — что мне следует сделать; в косвенном вопросе обычный порядок слов.", "What should I do first?", "Что мне сначала сделать?", "Should — следует/нужно; в вопросе ставится перед I.")
    ],
    ("На работе", "Разговор с начальником", "A2"): [
        ("Объясни начальнику, что закончил срочную задачу и можешь взять следующую.", "I've finished the urgent task, so I can take on something else.", "I've finished — Present Perfect: задача уже завершена, результат важен сейчас. Take on — взять на себя задачу.", "Would you like me to take on another task?", "Хотите, чтобы я взял ещё одну задачу?", "Would you like me to — вежливо уточнить, хочет ли собеседник, чтобы я что-то сделал.")
    ],
    ("На работе", "Рабочие задания", "A1"): [
        ("Уточни, что именно нужно сделать.", "Could you show me what I need to do?", "Could you — вежливая просьба. What I need to do — что мне нужно сделать; это косвенный вопрос с обычным порядком слов.", "Do you understand the task?", "Ты понимаешь задание?", "Do you understand — вопрос в Present Simple.")
    ],
    ("На работе", "Рабочие задания", "A2"): [
        ("Скажи, что понял задание, но хочешь проверить срок выполнения.", "I understand the task, but I'd like to check when it needs to be finished.", "But противопоставляет две мысли. Needs to be finished — пассивная конструкция: должно быть завершено.", "When does this task need to be finished?", "Когда это задание должно быть закончено?", "Need to be + причастие: необходимость в пассивной форме.")
    ],
    ("На работе", "График и смены", "A1"): [
        ("Спроси, во сколько начинается твоя смена завтра.", "What time does my shift start tomorrow?", "What time — во сколько. После does глагол start используется без окончания -s.", "What time do you start tomorrow?", "Во сколько ты завтра начинаешь?", "Do you start — вопрос о времени начала работы.")
    ],
    ("На работе", "График и смены", "A2"): [
        ("Попроси поменять смену, потому что завтра тебе нужно решить семейный вопрос.", "Would it be possible to swap my shift tomorrow? I have a family matter to deal with.", "Would it be possible — вежливая просьба о возможности. Swap a shift — поменяться сменами. To deal with — решить/заняться вопросом.", "Who could I speak to about changing my shift?", "С кем я могу поговорить о смене моего графика?", "Who could I speak to — вежливый вопрос о том, к кому обратиться.")
    ],
    ("На работе", "Проблемы на работе", "A1"): [
        ("Скажи коллеге, что не можешь найти нужный инструмент.", "I can't find the tool I need.", "Can't — cannot, «не могу». I need уточняет, какой именно инструмент нужен.", "Do you need any help?", "Тебе нужна помощь?", "Do you need — вопрос о том, нужна ли помощь.")
    ],
    ("На работе", "Проблемы на работе", "A2"): [
        ("Объясни руководителю, что оборудование не работает и из-за этого ты не можешь продолжить.", "The equipment isn't working, so I can't continue with the job.", "Isn't working — Present Continuous для временной неисправности. So показывает следствие.", "Have you reported the problem?", "Ты сообщил о проблеме?", "Have you reported — Present Perfect: важно, сообщил ли ты к настоящему моменту.")
    ],
    ("Поиск работы", "Поиск вакансии", "A2"): [
        ("Объясни, какую работу ищешь и почему.", "I'm looking for a position where I can use my driving and communication skills.", "I'm looking for — ищу сейчас. Where вводит описание подходящей должности. Skills — навыки.", "What kind of position are you interested in?", "Какая должность вас интересует?", "What kind of — какого типа; are you interested in — вас интересует.")
    ],
    ("Поиск работы", "Условия работы", "A1"): [
        ("Спроси, нужно ли проходить обучение перед началом работы.", "Do I need any training before I start?", "Do I need — нужно ли мне. Before вводит действие, которое произойдёт раньше другого.", "Will the company provide training?", "Компания предоставит обучение?", "Will + глагол — вопрос о будущем.")
    ],
    ("Поиск работы", "Зарплата", "A1"): [
        ("Спроси, сколько платят за эту работу.", "How much does this job pay?", "How much — сколько. После does используем pay без окончания -s.", "Is the salary paid every week or every month?", "Зарплату выплачивают каждую неделю или каждый месяц?", "Is paid — пассивная форма: выплачивается.")
    ],
    ("Поиск работы", "Зарплата", "A2"): [
        ("Уточни, указана ли зарплата до или после вычета налогов.", "Could you tell me whether that salary is before or after tax?", "Could you tell me whether — вежливый косвенный вопрос. Before or after tax — до или после налога.", "Are there any bonuses on top of the basic salary?", "Есть ли дополнительные премии помимо основной зарплаты?", "On top of — сверх/помимо; basic salary — основная зарплата.")
    ],
    ("Поиск работы", "График", "A1"): [
        ("Спроси, сколько часов в день нужно работать.", "How many hours a day do I have to work?", "How many hours — сколько часов. Have to выражает необходимость; после do используем have.", "Do you work five days a week?", "Вы работаете пять дней в неделю?", "Five days a week — пять дней в неделю.")
    ],
    ("Поиск работы", "График", "A2"): [
        ("Спроси, можно ли заранее узнать расписание смен на следующую неделю.", "Could I get next week's shift schedule in advance?", "Could I get — вежливая просьба. In advance — заранее. Next week's — следующей недели.", "How far in advance is the schedule published?", "За какое время публикуют расписание?", "How far in advance — насколько заранее; is published — пассивная форма.")
    ],
    ("Поиск работы", "Отклик на вакансию", "A1"): [
        ("Скажи по телефону, что звонишь по объявлению о работе.", "Hello, I'm calling about your job advertisement.", "I'm calling — Present Continuous для действия сейчас. Job advertisement — объявление о работе.", "Are you calling about the driver position?", "Вы звоните насчёт вакансии водителя?", "Are you calling — вопрос о том, по какому поводу человек звонит.")
    ],
    ("Поиск работы", "Отклик на вакансию", "A2"): [
        ("Скажи, что отправил резюме и хотел бы узнать, получили ли его.", "I sent my CV yesterday and wanted to check whether you received it.", "Sent — Past Simple, действие завершено вчера. Whether вводит косвенный вопрос «получили ли».", "Could you come in for an interview this week?", "Вы могли бы прийти на собеседование на этой неделе?", "Could you — вежливое предложение/просьба.")
    ],
    ("В магазине", "Поиск товара", "A1"): [
        ("Спроси, где найти нужный товар.", "Excuse me, where can I find the rice?", "Excuse me — вежливое обращение. Where can I find — где я могу найти.", "Hello. Can I help you find anything?", "Здравствуйте. Помочь вам что-нибудь найти?", "Excuse me — вежливое обращение. Where can I find — где я могу найти.")
    ],
    ("В магазине", "Поиск товара", "A2"): [
        ("Спроси, где найти рис, и уточни, в каком отделе находятся крупы.", "Excuse me, could you tell me where I can find the rice? Is it in the rice and pasta aisle?", "Could you tell me — вежливая просьба. Where I can find — косвенный вопрос. Aisle — проход/ряд в магазине.", "Are you looking for anything else while you're here?", "Вы ищете что-нибудь ещё, пока вы здесь?", "Are you looking for — Present Continuous для действия сейчас; anything else — что-нибудь ещё."),
    ],
    ("В магазине", "Размер и цвет", "A1"): [
        ("Спроси, есть ли эта вещь другого цвета.", "Do you have this in blue?", "Do you have — есть ли у вас; in blue — синего цвета.", "What colour are you looking for?", "Какой цвет вы ищете?", "Do you have — есть ли у вас; in blue — синего цвета.")
    ],
    ("В магазине", "Размер и цвет", "A2"): [
        ("Уточни, есть ли эта вещь в синем цвете, и спроси, можно ли посмотреть другие варианты.", "Do you have this in blue? If not, could I see which other colours are available?", "If not — если нет. Could I see — вежливая просьба. Available — доступные в наличии.", "Would you like to try a different colour?", "Хотите примерить вещь другого цвета?", "Would you like to — вежливое предложение; try — попробовать/примерить."),
    ],
    ("В магазине", "Возврат товара", "A1"): [
        ("Скажи, что хочешь вернуть товар, потому что он не работает.", "I'd like to return this because it doesn't work.", "I'd like to — я хотел бы; return — вернуть; doesn't work — не работает.", "Hello. What can I do for you?", "Здравствуйте. Чем я могу вам помочь?", "I'd like to — я хотел бы; return — вернуть; doesn't work — не работает.")
    ],
    ("В магазине", "Возврат товара", "A2"): [
        ("Объясни продавцу, что хочешь вернуть товар, потому что он не работает, и уточни, нужен ли чек.", "I'd like to return this item because it doesn't work. Do you need to see the receipt?", "Return an item — вернуть товар. Because вводит причину. Receipt — чек. Do you need — вопрос о необходимости.", "Could you show me what is wrong with the item?", "Не могли бы вы показать, что именно не так с товаром?", "What is wrong with — что не так с; could you — вежливая просьба."),
    ],
    ("На улице", "Как найти дорогу", "A2"): [
        ("Спроси прохожего, как пройти к ближайшей автобусной остановке, и уточни, далеко ли она.", "Could you tell me how to get to the nearest bus stop? Is it within walking distance?", "Could you tell me — вежливая просьба. How to get to — как добраться до. Within walking distance — в пешей доступности.", "Is there a bus stop near here, or do I need to walk further?", "Здесь поблизости есть автобусная остановка или мне нужно пройти дальше?", "Is there — есть ли; near here — поблизости; do I need to — нужно ли мне. Вопрос уточняет маршрут."),
    ],
    ("На улице", "Вопрос прохожему", "A1"): [
        ("Вежливо попроси прохожего помочь найти адрес.", "Excuse me, could you help me find this address?", "Excuse me — извините; could you help me — не могли бы вы помочь.", "Excuse me, are you looking for an address?", "Извините, вы ищете какой-то адрес?", "Excuse me — извините; could you help me — не могли бы вы помочь.")
    ],
    ("На улице", "Вопрос прохожему", "A2"): [
        ("Попроси прохожего помочь найти адрес и уточни, правильно ли ты идёшь.", "Could you help me find this address? Am I walking in the right direction?", "Could you help me — вежливая просьба. In the right direction — в правильном направлении.", "Do you have the address written down?", "У вас адрес записан?", "Do you have — вопрос о наличии; written down — записанный."),
    ],
    ("На улице", "Ориентиры", "A1"): [
        ("Спроси, находится ли банк рядом с супермаркетом.", "Is the bank near the supermarket?", "Is ... near — находится ли рядом.", "Excuse me. Is there anything I can help you with?", "Извините. Я могу вам чем-нибудь помочь?", "Is ... near — находится ли рядом.")
    ],
    ("На улице", "Помощь на улице", "A1"): [
        ("Попроси вызвать помощь.", "Please, could you call for help?", "Could you — вежливая просьба; call for help — вызвать помощь.", "What's happened? Does someone need help?", "Что случилось? Кому-то нужна помощь?", "Could you — вежливая просьба; call for help — вызвать помощь.")
    ],
    ("На улице", "Помощь на улице", "A2"): [
        ("Попроси прохожего вызвать помощь и объясни, что человеку рядом стало плохо.", "Could you call for help, please? Someone nearby isn't feeling well.", "Call for help — вызвать помощь. Someone nearby — кто-то поблизости. Isn't feeling well — плохо себя чувствует.", "Is anyone hurt, or do you need an ambulance?", "Кто-нибудь пострадал или вам нужна скорая помощь?", "Is anyone hurt — вопрос о состоянии; do you need — вопрос о необходимости."),
    ],
    ("На транспорте", "Автобус и остановка", "A2"): [
        ("Уточни у водителя, останавливается ли автобус возле центра города, и сколько ехать.", "Does this bus stop near the city centre? How long does it usually take to get there?", "Does this bus stop — вопрос в Present Simple. How long does it take — сколько времени занимает. Usually — обычно.", "Would you mind telling me when I should get off for the city centre?", "Не могли бы вы сказать, когда мне выходить, чтобы попасть в центр города?", "Would you mind telling me — очень вежливая просьба; get off — выходить из транспорта."),
    ],
    ("На транспорте", "Покупка билета", "A1"): [
        ("Попроси билет до центра города.", "A ticket to the city centre, please.", "A ticket to — билет до; please — пожалуйста.", "Hello. Where would you like to go?", "Здравствуйте. Куда вы хотите поехать?", "A ticket to — билет до; please — пожалуйста.")
    ],
    ("На транспорте", "Покупка билета", "A2"): [
        ("Купи билет до центра города и уточни, нужно ли делать пересадку.", "Could I have a ticket to the city centre, please? Do I need to change buses?", "Could I have — вежливая просьба. Change buses — пересесть на другой автобус.", "Would you like a single or a return ticket?", "Вам билет в одну сторону или туда и обратно?", "Would you like — вежливый вопрос о выборе; single/return ticket — билет в одну сторону/туда и обратно."),
    ],
    ("На транспорте", "Маршрут", "A1"): [
        ("Спроси, какой автобус идёт до вокзала.", "Which bus goes to the station?", "Which bus — какой автобус; goes to — идёт до.", "Excuse me. Where do you need to go?", "Извините. Куда вам нужно добраться?", "Which bus — какой автобус; goes to — идёт до.")
    ],
    ("На транспорте", "Поезд и метро", "A1"): [
        ("Спроси, с какой платформы отправляется поезд.", "Which platform does the train leave from?", "Which platform — какая платформа; leave from — отправляться с.", "Can I help you find your train?", "Помочь вам найти свой поезд?", "Which platform — какая платформа; leave from — отправляться с.")
    ],
    ("На транспорте", "Поезд и метро", "A2"): [
        ("Уточни, с какой платформы отправляется поезд, и спроси, где проверить номер платформы.", "Which platform does the train leave from? Where can I check if the platform changes?", "Leave from — отправляться с. If the platform changes — если платформа изменится. Check — проверить.", "Is this the correct platform for the train to Manchester?", "Это правильная платформа для поезда до Манчестера?", "Correct platform — правильная платформа; for the train to — для поезда до."),
    ],
    ("С другом", "Планы", "A1"): [
        ("Скажи другу, что свободен в субботу.", "I'm free on Saturday. What shall we do?", "I'm free — я свободен; shall we — давай/может, мы.", "I'm free on Saturday?", "Скажи другу, что свободен в субботу?", "I'm free — я свободен; shall we — давай/может, мы.")
    ],
    ("С другом", "Планы", "A2"): [
        ("Скажи другу, что свободен в субботу, и предложи вместе выбрать занятие.", "I'm free on Saturday, so we could go somewhere together. What would you feel like doing?", "So — поэтому. Could — предложение. Feel like doing — хотеть/быть настроенным что-то сделать.", "Have you made any plans for Saturday yet?", "Ты уже строил планы на субботу?", "Have you made — Present Perfect; yet — уже/пока ещё."),
    ],
    ("С другом", "Повседневный разговор", "A1"): [
        ("Спроси друга, как прошёл его день.", "How was your day?", "How was — как прошёл; your day — твой день.", "Hi! How are things going?", "Привет! Как дела?", "How was — как прошёл; your day — твой день.")
    ],
    ("С другом", "Приглашение", "A2"): [
        ("Пригласи друга выпить кофе завтра и предложи встретиться после обеда.", "Would you like to meet for a coffee tomorrow? I'm free after lunch, if that works for you.", "Would you like to — приглашение. I'm free — я свободен. If that works for you — если тебе удобно.", "Are you doing anything tomorrow afternoon?", "Ты чем-нибудь занят завтра днём?", "Present Continuous может описывать запланированные дела на ближайшее будущее."),
    ],
    ("С другом", "Совместные дела", "A1"): [
        ("Предложи вместе сходить в магазин.", "Shall we go to the shop together?", "Shall we — предложение сделать что-то вместе; together — вместе.", "Do you need to go shopping today?", "Тебе сегодня нужно сходить за покупками?", "Shall we — предложение сделать что-то вместе; together — вместе.")
    ],
    ("С другом", "Совместные дела", "A2"): [
        ("Предложи другу вместе сходить в магазин и спроси, когда ему удобно.", "Shall we go to the shop together later? Let me know what time would suit you.", "Shall we — предложение совместного действия. Later — позже. Would suit you — тебе подошло бы.", "Do you need anything from the shop?", "Тебе что-нибудь нужно из магазина?", "Do you need — вопрос о необходимости; anything — что-нибудь."),
    ],
    ("В ресторане", "Напитки", "A1"): [
        ("Закажи стакан воды без льда.", "Could I have a glass of water without ice, please?", "Could I have — вежливый заказ; without ice — без льда.", "What would you like to drink?", "Что вы хотели бы выпить?", "Could I have — вежливый заказ; without ice — без льда.")
    ],
    ("В ресторане", "Напитки", "A2"): [
        ("Закажи стакан воды без льда и уточни, можно ли принести её вместе с едой.", "Could I have a glass of water without ice, please? Could you bring it with the food?", "Could I have — вежливый заказ. Without ice — без льда. Bring it with — принести вместе с.", "Would you like still or sparkling water?", "Вы хотите негазированную или газированную воду?", "Would you like — вежливый вопрос о предпочтении; still/sparkling — негазированная/газированная."),
    ],
    ("В ресторане", "Просьба к официанту", "A1"): [
        ("Попроси официанта принести меню.", "Could we have the menu, please?", "Could we have — вежливая просьба; menu — меню.", "Good evening. Are you ready to order?", "Добрый вечер. Вы готовы сделать заказ?", "Could we have — вежливая просьба; menu — меню.")
    ],
    ("В ресторане", "Просьба к официанту", "A2"): [
        ("Попроси официанта принести меню и уточни, есть ли сегодня специальное блюдо.", "Could we have the menu, please? Also, is there a special dish today?", "Could we have — вежливая просьба. Also — также. Special dish — специальное блюдо дня.", "Are you ready to order, or would you like a few more minutes?", "Вы готовы сделать заказ или вам нужно ещё несколько минут?", "Would you like — вежливая форма; a few more minutes — ещё несколько минут."),
    ],
    ("В ресторане", "Оплата счёта", "A1"): [
        ("Попроси счёт.", "Could we have the bill, please?", "Could we have — не могли бы вы принести; bill — счёт.", "Was everything all right with your meal?", "Всё ли вам понравилось?", "Could we have — не могли бы вы принести; bill — счёт.")
    ],
    ("В ресторане", "Оплата счёта", "A2"): [
        ("Попроси счёт и уточни, можно ли разделить оплату на две карты.", "Could we have the bill, please? Would it be possible to split the payment between two cards?", "Could we have — вежливая просьба. Split the payment — разделить оплату. Between two cards — на две карты.", "Would you like to pay together or separately?", "Вы хотите оплатить вместе или отдельно?", "Would you like to — вежливый вопрос о предпочтении; separately — отдельно."),
    ],
    ("На прогулке", "Планы на прогулку", "A1"): [
        ("Предложи прогуляться в парке после обеда.", "Let's go for a walk in the park after lunch.", "Let's — давай; go for a walk — пойти прогуляться.", "Do you have any plans for this afternoon?", "У тебя есть планы на сегодняшний день после обеда?", "Let's — давай; go for a walk — пойти прогуляться.")
    ],
    ("На прогулке", "Погода", "A2"): [
        ("Опиши погоду и объясни, почему ты предпочитаешь гулять в такую погоду или оставаться дома.", "It's quite cold and windy today, so I'd rather take a short walk and then go somewhere warm.", "Quite — довольно. So вводит следствие. I'd rather — я бы предпочёл; после rather используется начальная форма глагола.", "Do you think the weather will improve later?", "Как думаешь, погода позже улучшится?", "Will improve — Future Simple для прогноза; later — позже."),
    ],
    ("На прогулке", "Парк и город", "A1"): [
        ("Спроси, где находится вход в парк.", "Where is the entrance to the park?", "Entrance — вход; to the park — в парк.", "Are you looking for the park entrance?", "Вы ищете вход в парк?", "Entrance — вход; to the park — в парк.")
    ],
    ("На прогулке", "Парк и город", "A2"): [
        ("Уточни, где вход в парк, и спроси, есть ли рядом удобная парковка.", "Could you tell me where the main entrance to the park is? Is there a car park nearby?", "Main entrance — главный вход. Косвенный вопрос: where the entrance is. Nearby — поблизости.", "Are you planning to walk around the lake as well?", "Ты также планируешь прогуляться вокруг озера?", "Are you planning — Present Continuous о планах; as well — тоже."),
    ],
    ("На прогулке", "Встреча", "A1"): [
        ("Скажи, что уже пришёл и ждёшь у главного входа.", "I'm here. I'm waiting by the main entrance.", "I'm waiting — я жду; by — возле; main entrance — главный вход.", "I'm here?", "Скажи, что уже пришёл и ждёшь у главного входа?", "I'm waiting — я жду; by — возле; main entrance — главный вход.")
    ],
    ("На прогулке", "Встреча", "A2"): [
        ("Напиши другу, что уже пришёл, ждёшь у главного входа и уточни, скоро ли он будет.", "I've arrived and I'm waiting by the main entrance. Let me know when you're getting close.", "I've arrived — Present Perfect, результат к настоящему моменту. By the entrance — у входа. Getting close — приближаться.", "Sorry, I'm running about ten minutes late. Can you wait?", "Извини, я опаздываю примерно на десять минут. Можешь подождать?", "Running late — опаздывать; about ten minutes — примерно на десять минут."),
    ],
    ("Знакомство", "Первое знакомство", "A2"): [
        ("Представься новому знакомому и добавь, чем занимаешься в свободное время.", "Hi, I'm Kholmat. It's nice to meet you. I make videos in my free time.", "It's nice to meet you — приятно познакомиться. In my free time — в свободное время.", "What brought you here, and what do you do?", "Что привело тебя сюда и чем ты занимаешься?", "What brought you here — что привело тебя сюда; what do you do — чем занимаешься."),
    ],
    ("Знакомство", "Имя и страна", "A1"): [
        ("Скажи своё имя и страну.", "My name is Kholmat, and I'm from Uzbekistan.", "My name is — меня зовут; I'm from — я из.", "Hello! Could you introduce yourself?", "Здравствуйте! Не могли бы вы представиться?", "My name is — меня зовут; I'm from — я из.")
    ],
    ("Знакомство", "Имя и страна", "A2"): [
        ("Назови своё имя и страну, а затем спроси нового знакомого, откуда он приехал.", "My name is Kholmat, and I'm from Uzbekistan. Where are you originally from?", "Originally — изначально/родом. Where are you from — откуда ты родом.", "Have you lived here for a long time?", "Ты давно здесь живёшь?", "Have you lived — Present Perfect для периода, который продолжается до настоящего; for a long time — долго."),
    ],
    ("Знакомство", "Работа и интересы", "A1"): [
        ("Скажи, что делаешь видео и работаешь водителем такси.", "I make videos and work as a taxi driver.", "Make videos — делаю видео; work as — работать кем-либо.", "What do you do for work?", "Кем вы работаете?", "Make videos — делаю видео; work as — работать кем-либо.")
    ],
    ("Знакомство", "Вежливые вопросы", "A1"): [
        ("Вежливо спроси, откуда человек приехал.", "May I ask where you're from?", "May I ask — можно спросить; косвенный вопрос сохраняет порядок слов.", "Would you like to ask me something?", "Вы хотели бы меня о чём-нибудь спросить?", "May I ask — можно спросить; косвенный вопрос сохраняет порядок слов.")
    ],
    ("Знакомство", "Вежливые вопросы", "A2"): [
        ("Вежливо спроси, откуда человек приехал, и поинтересуйся, давно ли он здесь живёт.", "May I ask where you're from? Have you been living here long?", "May I ask — вежливое вступление. Have you been living — Present Perfect Continuous для продолжающегося периода.", "What do you like most about living here?", "Что тебе больше всего нравится в жизни здесь?", "What ... most — что больше всего; living here — жизнь здесь."),
    ],
    ("В аэропорту", "Регистрация", "A2"): [
        ("Обратись к сотруднику, скажи, что хочешь зарегистрироваться на рейс, и уточни, где оставить багаж.", "I'd like to check in for my flight to London. Could you tell me where to drop off my luggage?", "I'd like to — вежливая форма просьбы. Check in — зарегистрироваться. Drop off luggage — сдать багаж.", "Where are you flying today, and do you have any bags to check in?", "Куда вы сегодня летите и есть ли у вас багаж для регистрации?", "Where are you flying — вопрос о направлении; bags to check in — багаж, который нужно сдать."),
    ],
    ("В аэропорту", "Паспортный контроль", "A1"): [
        ("Передай паспорт сотруднику.", "Here's my passport.", "Here's — вот; passport — паспорт.", "May I see your passport, please?", "Покажите, пожалуйста, ваш паспорт.", "Here's — вот; passport — паспорт.")
    ],
    ("В аэропорту", "Паспортный контроль", "A2"): [
        ("Передай паспорт сотруднику и объясни, что приехал в гости на две недели.", "Here is my passport. I'm visiting for two weeks, and I'm staying with a friend.", "Here is — вот. I'm visiting — временная ситуация. For two weeks — на две недели.", "How long are you planning to stay in the country?", "Как долго вы планируете оставаться в стране?", "How long — как долго; are you planning — вопрос о планах."),
    ],
    ("В аэропорту", "Посадка", "A1"): [
        ("Спроси, началась ли посадка на твой рейс.", "Has boarding started for my flight?", "Has ... started — началось ли; boarding — посадка.", "Excuse me. Do you know if boarding has started?", "Извините. Вы не знаете, началась ли посадка?", "Has ... started — началось ли; boarding — посадка.")
    ],
    ("В аэропорту", "Посадка", "A2"): [
        ("Уточни, началась ли посадка на твой рейс, и спроси, через какой выход идти.", "Has boarding started for flight 204? Could you tell me which gate I should go to?", "Has boarding started — Present Perfect о событии к настоящему моменту. Which gate — какой выход. Should go to — куда следует идти.", "May I see your boarding pass, please?", "Можно посмотреть ваш посадочный талон?", "May I — вежливая просьба; boarding pass — посадочный талон."),
    ],
    ("В аэропорту", "Багаж", "A1"): [
        ("Спроси, где получить зарегистрированный багаж.", "Where can I collect my checked luggage?", "Collect — получить; checked luggage — зарегистрированный багаж.", "Can I help you with your luggage?", "Помочь вам с багажом?", "Collect — получить; checked luggage — зарегистрированный багаж.")
    ],
    ("В гостинице", "Заселение", "A2"): [
        ("Сообщи на стойке регистрации, что у тебя бронь на две ночи, и спроси, во сколько завтрак.", "I have a reservation under the name Kholmat for two nights. Could you tell me what time breakfast is served?", "Under the name — на имя. For two nights — на две ночи. What time breakfast is served — косвенный вопрос с порядком слов как в утверждении.", "Could I see your booking confirmation, please?", "Могу я посмотреть подтверждение вашего бронирования?", "Could I — вежливая просьба; booking confirmation — подтверждение бронирования."),
    ],
    ("В гостинице", "Бронирование", "A1"): [
        ("Забронируй номер на две ночи.", "I'd like to book a room for two nights.", "I'd like to book — я хотел бы забронировать; for two nights — на две ночи.", "Hello. What kind of room would you like to book?", "Здравствуйте. Какой номер вы хотели бы забронировать?", "I'd like to book — я хотел бы забронировать; for two nights — на две ночи.")
    ],
    ("В гостинице", "Бронирование", "A2"): [
        ("Забронируй номер на две ночи и уточни, включён ли завтрак в стоимость.", "I'd like to book a double room for two nights. Could you confirm whether breakfast is included?", "Double room — двухместный номер. Confirm whether — подтвердить, включено ли. Косвенный вопрос с прямым порядком слов.", "Would you prefer a room with a view or a quieter room?", "Вы предпочли бы номер с видом или более тихий номер?", "Would prefer — предпочли бы; quieter — сравнительная степень от quiet."),
    ],
    ("В гостинице", "Услуги гостиницы", "A1"): [
        ("Спроси, есть ли в отеле бесплатный Wi-Fi.", "Is Wi-Fi free at the hotel?", "Is ... free — бесплатно ли.", "Is there anything else you need in your room?", "Вам нужно что-нибудь ещё в номере?", "Is ... free — бесплатно ли.")
    ],
    ("В гостинице", "Выезд", "A1"): [
        ("Скажи, что хочешь выехать из номера.", "I'd like to check out, please.", "Check out — выехать из гостиницы.", "Good morning. Are you leaving today?", "Доброе утро. Вы сегодня уезжаете?", "Check out — выехать из гостиницы.")
    ],
    ("В гостинице", "Выезд", "A2"): [
        ("Сообщи, что хочешь выехать из номера, и уточни, можно ли оставить багаж до вечера.", "I'd like to check out, please. Would it be possible to leave my luggage here until this evening?", "Check out — выехать из гостиницы. Would it be possible — вежливая просьба «возможно ли». Until this evening — до сегодняшнего вечера.", "Could you please check the minibar before I leave?", "Не могли бы вы проверить мини-бар перед моим отъездом?", "Could you please — вежливая просьба; before I leave — перед тем, как я уйду."),
    ],
    ("С семьёй", "Дома", "A1"): [
        ("Скажи, что вернёшься домой после работы.", "I'll be home after work.", "I'll be — I will be; after work — после работы.", "What time will you be home today?", "Во сколько ты сегодня будешь дома?", "I'll be — I will be; after work — после работы.")
    ],
    ("С семьёй", "Дома", "A2"): [
        ("Сообщи семье, что вернёшься домой после работы, но можешь немного задержаться из-за пробок.", "I'll be home after work, although I might be a little late because of the traffic.", "Although — хотя. Might — возможно. Because of — из-за; после него существительное.", "What time do you think you'll get home?", "Как думаешь, во сколько ты будешь дома?", "Do you think you'll — вопрос о предположении; get home — добраться домой."),
    ],
    ("С семьёй", "С детьми", "A1"): [
        ("Скажи ребёнку, что пора делать домашнее задание.", "It's time to do your homework.", "It's time to — пора; homework — домашнее задание.", "Have you got everything ready for your homework?", "Ты уже всё подготовил для домашнего задания?", "It's time to — пора; homework — домашнее задание.")
    ],
    ("С семьёй", "С детьми", "A2"): [
        ("Объясни ребёнку, что пора делать домашнее задание, и предложи помочь с трудным заданием.", "It's time to get your homework done. I can help you with any questions you find difficult.", "Get your homework done — закончить домашнее задание. I can help — я могу помочь. Find difficult — которые кажутся трудными.", "Which subject would you like to start with?", "С какого предмета ты хотел бы начать?", "Would like to — хотел бы; start with — начать с."),
    ],
    ("С семьёй", "Семейные планы", "A2"): [
        ("Расскажи, что вы хотите провести выходные вместе, потому что давно не отдыхали всей семьёй.", "We'd like to spend the weekend together because we haven't had much family time lately.", "We'd like to — мы хотели бы. Present Perfect haven't had описывает период до настоящего момента. Lately — в последнее время.", "What would you like to do together this weekend?", "Что бы вы хотели вместе сделать в эти выходные?", "Would like to — вежливое выражение желания; together — вместе."),
    ],
    ("С семьёй", "Домашние дела", "A1"): [
        ("Попроси помочь накрыть на стол.", "Can you help me set the table?", "Can you help me — можешь помочь; set the table — накрыть на стол.", "Can you give me a hand in the kitchen?", "Можешь помочь мне на кухне?", "Can you help me — можешь помочь; set the table — накрыть на стол.")
    ],
    ("У врача", "Запись на приём", "A1"): [
        ("Попроси записать тебя к врачу на завтра.", "I'd like to make an appointment for tomorrow.", "Make an appointment — записаться на приём.", "Hello. When would you like to see the doctor?", "Здравствуйте. Когда вы хотели бы попасть к врачу?", "Make an appointment — записаться на приём.")
    ],
    ("У врача", "Описание самочувствия", "A2"): [
        ("Объясни врачу, что у тебя болит горло уже два дня, и скажи, что у тебя также небольшая температура.", "I've had a sore throat for two days, and I also have a slight temperature.", "I've had — Present Perfect: состояние началось раньше и продолжается сейчас. For two days — в течение двух дней. Slight temperature — небольшая температура.", "Do you have any other symptoms, such as a cough or a fever?", "У вас есть другие симптомы, например кашель или жар?", "Do you have — вопрос о наличии; such as вводит примеры."),
    ],
    ("У врача", "Вопросы врача", "A1"): [
        ("Ответь, что симптомы начались вчера.", "The symptoms started yesterday.", "Started — Past Simple, начались в прошлом.", "When did you first notice the symptoms?", "Когда вы впервые заметили эти симптомы?", "Started — Past Simple, начались в прошлом.")
    ],
    ("У врача", "Вопросы врача", "A2"): [
        ("Расскажи врачу, что симптомы начались вчера, и уточни, усилились ли они сегодня.", "The symptoms started yesterday, and they've become a little worse today.", "Started — Past Simple для начала в прошлом. They've become — Present Perfect для изменения к настоящему моменту. Worse — хуже.", "Have you taken any medicine since the symptoms started?", "Вы принимали какие-нибудь лекарства с тех пор, как начались симптомы?", "Have you taken — Present Perfect; since вводит начальную точку периода."),
    ],
    ("У врача", "Аптека", "A1"): [
        ("Попроси средство от головной боли.", "Could I have something for a headache, please?", "Something for — что-нибудь от; headache — головная боль.", "Hello. What do you need today?", "Здравствуйте. Что вам сегодня нужно?", "Something for — что-нибудь от; headache — головная боль.")
    ],
    ("У врача", "Аптека", "A2"): [
        ("Попроси в аптеке средство от головной боли и уточни, как часто его можно принимать.", "Could you recommend something for a headache? I'd also like to know how often I should take it.", "Recommend — рекомендовать. I'd like to know — я хотел бы узнать. How often I should take — косвенный вопрос.", "Are you taking any other medication at the moment?", "Вы сейчас принимаете какие-нибудь другие лекарства?", "Are you taking — Present Continuous для текущей ситуации; at the moment — в данный момент."),
    ],
    ("По телефону", "Позвонить человеку", "A1"): [
        ("Поздоровайся и спроси, удобно ли человеку говорить.", "Hi, is this a good time to talk?", "Is this a good time — сейчас удобно ли.", "Hello, this is John speaking. Who's calling, please?", "Здравствуйте, это Джон. Кто звонит, пожалуйста?", "Is this a good time — сейчас удобно ли.")
    ],
    ("По телефону", "Позвонить человеку", "A2"): [
        ("Позвони человеку, поздоровайся и вежливо уточни, удобно ли ему сейчас разговаривать.", "Hello, it's Kholmat. I was wondering if this is a convenient time to talk.", "I was wondering if — очень вежливое вступление к вопросу. Convenient — удобный. Time to talk — время поговорить.", "Can I call you back in half an hour?", "Могу я перезвонить тебе через полчаса?", "Call back — перезвонить; in half an hour — через полчаса."),
    ],
    ("По телефону", "Оставить сообщение", "A1"): [
        ("Попроси передать человеку, чтобы он тебе перезвонил.", "Could you ask him to call me back, please?", "Ask him to — попросить его; call back — перезвонить.", "I'm afraid he's not available right now. Can I take a message?", "Боюсь, сейчас его нет на месте. Могу я передать ему сообщение?", "Ask him to — попросить его; call back — перезвонить.")
    ],
    ("По телефону", "Оставить сообщение", "A2"): [
        ("Попроси передать человеку, чтобы он перезвонил, и оставь свой номер.", "Could you ask him to call me back when he's available? My number is ...", "Ask him to — попросить его. When he's available — когда он будет свободен. Call me back — перезвонить мне.", "Would you like to leave a message for him?", "Вы хотите оставить ему сообщение?", "Would you like to — вежливый вопрос о желании; leave a message — оставить сообщение."),
    ],
    ("По телефону", "Попросить повторить", "A2"): [
        ("Объясни собеседнику, что связь плохая, и попроси повторить последнюю часть медленнее.", "I'm sorry, the connection is quite poor. Could you repeat the last part a little more slowly, please?", "I'm sorry — вежливое вступление. Connection is poor — связь плохая. Repeat the last part — повторить последнюю часть.", "Sorry, could you repeat the address? I didn't catch the last number.", "Извините, не могли бы вы повторить адрес? Я не расслышал последнюю цифру.", "Didn't catch — разговорное выражение «не расслышал/не уловил»; could you repeat — вежливая просьба."),
    ],
    ("По телефону", "Рабочий звонок", "A1"): [
        ("Ответь на рабочий звонок и назови компанию.", "Good morning, this is the office. How can I help you?", "This is — стандартное представление по телефону; How can I help — чем могу помочь.", "Good morning, this is the office?", "Ответь на рабочий звонок и назови компанию?", "This is — стандартное представление по телефону; How can I help — чем могу помочь.")
    ],
    ("На стройке", "Инструменты", "A1"): [
        ("Попроси передать тебе молоток.", "Could you pass me the hammer, please?", "Could you pass me — не мог бы ты передать; hammer — молоток.", "What tool do you need?", "Какой инструмент тебе нужен?", "Could you pass me — не мог бы ты передать; hammer — молоток.")
    ],
    ("На стройке", "Инструменты", "A2"): [
        ("Попроси передать молоток и уточни, где лежат остальные инструменты.", "Could you pass me the hammer, please? I can't see where the rest of the tools have been put.", "Could you pass me — вежливая просьба. The rest of — остальные. Have been put — Present Perfect Passive.", "Which tools do you still need for this job?", "Какие инструменты тебе ещё нужны для этой работы?", "Still need — всё ещё нужны; for this job — для этой работы."),
    ],
    ("На стройке", "Задания", "A1"): [
        ("Спроси, какую часть стены нужно покрасить.", "Which part of the wall should I paint?", "Which part — какую часть; should I — мне следует.", "Which area are you going to work on?", "На каком участке ты будешь работать?", "Which part — какую часть; should I — мне следует.")
    ],
    ("На стройке", "Безопасность", "A2"): [
        ("Объясни коллеге, что перед началом работы нужно надеть каску и другую защиту.", "Before we start work, we need to put on our hard hats and safety equipment.", "Before — до того как. Need to — нужно. Put on — надеть. Safety equipment — защитное оборудование.", "Have you checked that everyone is wearing the required safety gear?", "Ты проверил, что все надели необходимые средства защиты?", "Have you checked — Present Perfect; everyone is wearing — все сейчас носят; safety gear — средства защиты."),
    ],
    ("На стройке", "Общение с бригадой", "A1"): [
        ("Поздоровайся с бригадой и спроси, с чего начать.", "Morning, everyone. What should I start with?", "Everyone — все; what should I — что мне следует.", "Morning, everyone?", "Поздоровайся с бригадой и спроси, с чего начать?", "Everyone — все; what should I — что мне следует.")
    ],
    ("На стройке", "Общение с бригадой", "A2"): [
        ("Поздоровайся с бригадой, спроси, с чего начать, и уточни, кто будет руководить работой.", "Morning, everyone. What should I start with today, and who should I report to?", "What should I — что мне следует. Start with — начать с. Report to — отчитываться перед/кому подчиняться.", "Have you worked with this team before?", "Ты раньше работал с этой бригадой?", "Have you worked — Present Perfect об опыте до настоящего момента; before — раньше."),
    ],
    ("Покупка одежды", "Размер", "A2"): [
        ("Уточни, есть ли этот размер, и спроси, можно ли заказать его, если сейчас его нет.", "Do you have this size in stock? If not, could you order it for me?", "Do you have ... in stock? — есть ли в наличии. If not — если нет. Could you order — не могли бы вы заказать.", "Could you check whether this size is available in another branch?", "Не могли бы вы проверить, есть ли этот размер в другом филиале?", "Whether вводит косвенный вопрос с прямым порядком слов; available — доступен/есть в наличии.")
    ],
    ("Покупка одежды", "Цвет", "A1"): [
        ("Спроси, есть ли эта куртка в чёрном цвете.", "Do you have this jacket in black?", "In black — чёрного цвета.", "What colour would you prefer?", "Какой цвет вы предпочитаете?", "In black — чёрного цвета.")
    ],
    ("Покупка одежды", "Цвет", "A2"): [
        ("Уточни, есть ли куртка в чёрном цвете, и спроси, можно ли заказать её, если нужного размера нет.", "Do you have this jacket in black? If you don't have my size, could you order it for me?", "If you don't have — условие. Could you order — вежливая просьба. My size — мой размер.", "Would you like to see a similar jacket in another colour?", "Хотите посмотреть похожую куртку другого цвета?", "Would you like to — вежливое предложение; similar — похожий."),
    ],
    ("Покупка одежды", "Примерка", "A1"): [
        ("Спроси, где примерочная.", "Where is the fitting room?", "Fitting room — примерочная.", "Would you like to try this jacket on?", "Хотите примерить эту куртку?", "Fitting room — примерочная.")
    ],
    ("Покупка одежды", "Оплата и возврат", "A1"): [
        ("Спроси, можно ли оплатить картой.", "Can I pay by card?", "Pay by card — платить картой.", "How would you like to pay?", "Как вы хотели бы оплатить?", "Pay by card — платить картой.")
    ],
    ("Покупка одежды", "Оплата и возврат", "A2"): [
        ("Уточни, можно ли оплатить покупку картой, и спроси, какие условия возврата.", "Can I pay by card? Also, could you explain the return policy in case the size isn't right?", "Return policy — правила возврата. In case — на случай если. Isn't right — не подходит.", "Would you like a printed receipt or an electronic one?", "Вам нужен бумажный чек или электронный?", "Would you like — вежливый вопрос; printed/electronic — бумажный/электронный."),
    ],
    ("Учёба", "Урок", "A1"): [
        ("Скажи учителю, что готов начать урок.", "I'm ready to start the lesson.", "Ready to — готов; lesson — урок.", "Are you ready for today's lesson?", "Ты готов к сегодняшнему уроку?", "Ready to — готов; lesson — урок.")
    ],
    ("Учёба", "Урок", "A2"): [
        ("Скажи учителю, что готов начать урок, и попроси сначала повторить прошлую тему.", "I'm ready to start the lesson. Could we go over the previous topic before moving on?", "Go over — повторить/разобрать. Previous topic — предыдущая тема. Before moving on — прежде чем перейти дальше.", "What would you like to focus on in today's lesson?", "На чём ты хотел бы сосредоточиться на сегодняшнем уроке?", "Would like to — хотел бы; focus on — сосредоточиться на."),
    ],
    ("Учёба", "Домашнее задание", "A1"): [
        ("Скажи, что закончил домашнее задание.", "I've finished my homework.", "I've finished — Present Perfect, результат важен сейчас.", "Have you done your homework?", "Ты сделал домашнее задание?", "I've finished — Present Perfect, результат важен сейчас.")
    ],
    ("Учёба", "Вопрос учителю", "A2"): [
        ("Попроси учителя объяснить значение нового слова и привести пример его использования.", "Could you explain what this new word means and give me an example, please?", "Could you explain — вежливая просьба. What this word means — косвенный вопрос с прямым порядком слов. Give me an example — привести пример.", "Can you use this word in a sentence?", "Можете использовать это слово в предложении?", "Can you — просьба или вопрос о возможности; in a sentence — в предложении."),
    ],
    ("Учёба", "Экзамен", "A1"): [
        ("Спроси, когда начнётся экзамен.", "What time does the exam start?", "What time — во сколько; does ... start — начинается ли.", "Do you know what time the exam begins?", "Ты знаешь, во сколько начинается экзамен?", "What time — во сколько; does ... start — начинается ли.")
    ],
    ("Учёба", "Экзамен", "A2"): [
        ("Уточни время начала экзамена и спроси, за сколько минут нужно прийти.", "What time does the exam start, and how early should we arrive at the examination room?", "How early — насколько заранее. Should arrive — следует прибыть. Examination room — экзаменационная аудитория.", "Do you need any special materials for the exam?", "Тебе нужны какие-нибудь специальные материалы для экзамена?", "Do you need — вопрос о необходимости; materials — материалы."),
    ],
    ("В банке", "Открытие счёта", "A2"): [
        ("Обратись к сотруднику банка, чтобы открыть счёт, и уточни, какие документы нужны.", "I'd like to open a bank account. Could you tell me which documents I need to bring?", "I'd like to — вежливая просьба. Which documents I need to bring — косвенный вопрос, порядок слов как в утверждении.", "Would you prefer a current account or a savings account?", "Вы предпочитаете текущий счёт или сберегательный счёт?", "Would you prefer — вежливый вопрос о предпочтении; savings account — сберегательный счёт."),
    ],
    ("В банке", "Карта", "A1"): [
        ("Спроси, можно ли получить банковскую карту сегодня.", "Can I get my bank card today?", "Can I get — могу ли я получить.", "Hello. What can I help you with?", "Здравствуйте. Чем я могу вам помочь?", "Can I get — могу ли я получить.")
    ],
    ("В банке", "Перевод денег", "A1"): [
        ("Спроси, как перевести деньги на другой счёт.", "How can I transfer money to another account?", "Transfer money — перевести деньги; another account — другой счёт.", "Where would you like to send the money?", "Куда вы хотели бы отправить деньги?", "Transfer money — перевести деньги; another account — другой счёт.")
    ],
    ("В банке", "Перевод денег", "A2"): [
        ("Узнай, как перевести деньги на другой счёт, и уточни, сколько времени займёт перевод.", "Could you explain how I can transfer money to another account and how long the transfer usually takes?", "Could you explain — вежливая просьба. How long ... takes — косвенный вопрос. Usually — обычно.", "Are you transferring money within the country or abroad?", "Вы переводите деньги внутри страны или за границу?", "Within the country — внутри страны; abroad — за границу."),
    ],
    ("В банке", "Вопрос сотруднику", "A1"): [
        ("Спроси сотрудника, где можно получить выписку со счёта.", "Where can I get a statement for my account?", "Statement — выписка; account — счёт.", "What information do you need from your account?", "Какая информация по вашему счёту вам нужна?", "Statement — выписка; account — счёт.")
    ],
    ("В банке", "Вопрос сотруднику", "A2"): [
        ("Попроси выписку со счёта и уточни, можно ли получить её на английском языке.", "Could I get a bank statement for the last three months? Is it possible to have it in English?", "Bank statement — банковская выписка. For the last three months — за последние три месяца. Is it possible — возможно ли.", "Would you like the statement printed or sent by email?", "Вы хотите получить выписку на бумаге или по электронной почте?", "Would you like — вежливый вопрос; sent by email — отправленную по электронной почте."),
    ],
    ("Поиск квартиры", "Просмотр квартиры", "A2"): [
        ("Договорись о просмотре квартиры и уточни, можно ли прийти после работы.", "Would it be possible to view the apartment after work tomorrow? I can be there at around six.", "Would it be possible — вежливый запрос. View the apartment — осмотреть квартиру. At around six — примерно в шесть.", "How many people would be living in the apartment?", "Сколько человек будет жить в квартире?", "Would be living — Future Continuous в вопросе о предполагаемой ситуации."),
    ],
    ("Поиск квартиры", "Цена аренды", "A1"): [
        ("Спроси, сколько стоит аренда в месяц.", "How much is the rent per month?", "Rent — арендная плата; per month — в месяц.", "Would you like to know more about the apartment?", "Вы хотели бы узнать больше о квартире?", "Rent — арендная плата; per month — в месяц.")
    ],
    ("Поиск квартиры", "Условия", "A1"): [
        ("Спроси, разрешено ли держать домашних животных.", "Are pets allowed in the apartment?", "Pets — домашние животные; allowed — разрешены.", "Do you have any questions about the apartment rules?", "У вас есть вопросы о правилах проживания в квартире?", "Pets — домашние животные; allowed — разрешены.")
    ],
    ("Поиск квартиры", "Условия", "A2"): [
        ("Уточни, разрешено ли держать домашних животных, и спроси, есть ли дополнительные ограничения.", "Are pets allowed in the apartment? I'd also like to know if there are any other rules I should be aware of.", "Are pets allowed — пассивная конструкция. I'd also like to know — я также хотел бы узнать. Be aware of — знать/учитывать.", "Does the building have any restrictions on pets?", "В здании есть какие-нибудь ограничения на домашних животных?", "Does ... have — вопрос в Present Simple; restrictions on — ограничения на."),
    ],
    ("Поиск квартиры", "Договор", "A1"): [
        ("Скажи, что хочешь внимательно прочитать договор перед подписанием.", "I'd like to read the agreement carefully before I sign it.", "Carefully — внимательно; before I sign — прежде чем подпишу.", "Would you like to read the rental agreement first?", "Вы хотели бы сначала прочитать договор аренды?", "Carefully — внимательно; before I sign — прежде чем подпишу.")
    ],
    ("Поиск квартиры", "Договор", "A2"): [
        ("Объясни, что хочешь внимательно прочитать договор до подписания, и уточни, можно ли получить копию заранее.", "I'd like to read the rental agreement carefully before signing it. Could you send me a copy in advance?", "Rental agreement — договор аренды. Before signing — перед подписанием; после before можно использовать -ing. In advance — заранее.", "Would you like me to explain any part of the agreement?", "Хотите, я объясню какую-нибудь часть договора?", "Would you like me to — вежливое предложение помощи; any part — какую-нибудь часть."),
    ],
}



# Expanded, progressive sentence bank for the core A1/A2 introduction unit.
# Every tuple follows the six-field lesson format used by the trainer:
# Russian prompt, English model, grammar explanation, question, translation, question note.
CURRICULUM[("О себе", "Знакомство и общая информация", "A1")].extend([
    ("Поздоровайся и спроси, как дела.", "Hello! How are you today?", "Hello — привет. How are you? — как дела? Today добавляет вопросу контекст «сегодня».", "How are you today?", "Как ты сегодня?", "How are you? — устойчивый вопрос о самочувствии."),
    ("Скажи, что тебя зовут Алекс и что ты рад знакомству.", "My name is Alex, and I'm happy to meet you.", "My name is — меня зовут. And соединяет две части. I'm = I am; happy — счастлив/рад.", "Are you happy to be here?", "Ты рад быть здесь?", "Are you — вопрос с глаголом be: are ставится перед you."),
    ("Скажи, что ты из Узбекистана, но сейчас живёшь в Чирчике.", "I'm from Uzbekistan, but I live in Chirchiq now.", "But соединяет противоположные сведения. From — родом из; live in — жить в городе или стране; now — сейчас.", "Do you live in Chirchiq?", "Ты живёшь в Чирчике?", "Do ставится перед you в вопросе Present Simple."),
    ("Скажи, что ты живёшь с семьёй в небольшом доме.", "I live with my family in a small house.", "With — с кем-то. In — где. Прилагательное small стоит перед существительным house.", "Who do you live with?", "С кем ты живёшь?", "Who — кто/с кем; do помогает задать вопрос."),
    ("Расскажи, что у тебя есть два сына и дочь.", "I have two sons and a daughter.", "Have — иметь. Two sons — два сына; a daughter — одна дочь. Перед исчисляемым существительным в единственном числе нужен a/an.", "Do you have any children?", "У тебя есть дети?", "Do you have — вопрос о наличии; any часто используется в вопросах."),
    ("Скажи, что твоя семья очень важна для тебя.", "My family is very important to me.", "My — мой. Family в английском обычно согласуется как единственное число: is. Important to me — важно для меня.", "Is your family important to you?", "Твоя семья важна для тебя?", "Is ставится перед your family в вопросе."),
    ("Скажи, что ты работаешь водителем и создаёшь видео.", "I work as a driver and make videos.", "Work as — работать кем-то. Make videos — создавать видео. В Present Simple с I глаголы идут без окончания -s.", "What do you do for work?", "Кем ты работаешь?", "What do you do? — обычный вопрос о профессии."),
    ("Скажи, что ты работешь в городе, а вечером учишь английский.", "I work in town, and I study English in the evening.", "And соединяет два действия. In town — в городе; in the evening — вечером. Study — учиться.", "When do you study English?", "Когда ты учишь английский?", "When — когда; do ставится перед you."),
    ("Скажи, что ты говоришь по-русски и по-узбекски.", "I speak Uzbek and Russian.", "Speak — говорить на языке. Названия языков пишутся с заглавной буквы; перед ними обычно не ставится the.", "Do you speak English?", "Ты говоришь по-английски?", "Do + you + speak — вопрос в Present Simple."),
    ("Скажи, что ты немного говоришь по-английски.", "I speak a little English.", "A little — немного, небольшое количество. С языками можно сказать speak English или speak a little English.", "How much English do you speak?", "Насколько хорошо ты говоришь по-английски?", "How much — сколько/насколько; do you speak — вспомогательная конструкция вопроса."),
    ("Скажи, что тебе нравится смотреть документальные фильмы.", "I like watching documentaries.", "Like + глагол с -ing: like watching. Documentaries — документальные фильмы.", "What kind of films do you like?", "Какие фильмы тебе нравятся?", "What kind of — какого типа; do you like — тебе нравится."),
    ("Скажи, что в свободное время ты любишь гулять и слушать музыку.", "I like walking and listening to music in my free time.", "После like можно использовать walking/listening. In my free time — в свободное время.", "What do you do in your free time?", "Что ты делаешь в свободное время?", "What do you do — вопрос о привычных занятиях."),
    ("Скажи, что ты умеешь водить машину, но не умеешь плавать.", "I can drive a car, but I can't swim.", "Can — уметь/мочь. Отрицание — cannot или can't. После can/can't глагол без to и без -s.", "Can you drive?", "Ты умеешь водить машину?", "Can выносится в начало вопроса."),
    ("Скажи, что ты обычно встаёшь рано по будням.", "I usually get up early on weekdays.", "Usually — обычно. Наречие частоты обычно стоит перед основным глаголом. On weekdays — по будням.", "What time do you usually get up?", "Во сколько ты обычно встаёшь?", "What time — во сколько; do you get up — вопрос о привычке."),
    ("Скажи, что по выходным ты проводишь время с детьми.", "At weekends, I spend time with my children.", "At weekends — по выходным (британский вариант). Spend time with — проводить время с кем-либо.", "Who do you spend your weekends with?", "С кем ты проводишь выходные?", "Who — с кем; do помогает задать вопрос."),
    ("Скажи, что сегодня ты занят, но завтра свободен.", "I'm busy today, but I'm free tomorrow.", "I'm = I am. Busy — занят; free — свободен. But показывает противопоставление.", "Are you free tomorrow?", "Ты свободен завтра?", "Are you — вопрос с be; tomorrow — завтра."),
    ("Скажи, что сейчас ты изучаешь английский каждый день.", "I'm learning English, and I practise every day.", "I'm learning — Present Continuous для текущего периода. I practise — Present Simple для регулярного действия. Every day — каждый день.", "Are you learning English now?", "Ты сейчас учишь английский?", "Are you learning — вопрос в Present Continuous."),
    ("Скажи, что у тебя есть телефон и ты часто им пользуешься.", "I have a phone, and I use it every day.", "I have — у меня есть. It заменяет phone, чтобы не повторять существительное. Every day — каждый день.", "Do you use your phone for work?", "Ты пользуешься телефоном для работы?", "Do you use — вопрос в Present Simple; for work — для работы."),
    ("Скажи, что ты хочешь найти хорошую работу за границей.", "I want to find a good job abroad.", "Want to + начальная форма глагола: want to find. Good стоит перед job. Abroad — за границей.", "Where would you like to work?", "Где ты хотел бы работать?", "Would like to — вежливо выражает желание."),
    ("Скажи, что ты учишь английский, потому что он нужен тебе для работы.", "I study English because I need it for work.", "Because вводит причину. It заменяет English. Need — нуждаться; for work — для работы.", "Why do you study English?", "Почему ты учишь английский?", "Why — почему; do you study — вопрос о причине привычного действия.")
])

CURRICULUM[("О себе", "Знакомство и общая информация", "A2")].extend([
    ("Представься и расскажи, где ты живёшь и чем занимаешься.", "My name is Alex, and I live in Uzbekistan, where I work as a driver.", "And соединяет мысли. Where вводит дополнительную информацию о месте; work as — работать кем-то.", "Could you tell me where you live and what you do?", "Не мог бы ты рассказать, где живёшь и чем занимаешься?", "Косвенный вопрос после tell me: обычный порядок слов — where you live."),
    ("Скажи, что ты живёшь в Чирчике уже много лет и хорошо знаешь город.", "I've lived in Chirchiq for many years, so I know the town well.", "I've lived — Present Perfect: началось в прошлом и продолжается сейчас. For many years — много лет. So вводит результат.", "How long have you lived there?", "Как давно ты там живёшь?", "How long + Present Perfect спрашивает о длительности."),
    ("Объясни, что ты работаешь водителем, но хочешь сменить профессию.", "I work as a driver, but I'd like to move into a different field.", "But показывает противопоставление. I'd like = I would like. Move into a different field — перейти в другую сферу.", "Why would you like to change your career?", "Почему ты хотел бы сменить профессию?", "Would like to — хотел бы; change your career — сменить карьеру."),
    ("Расскажи, что раньше ты работал на стройке, а теперь занимаешься другими проектами.", "I used to work in construction, but now I focus on different projects.", "Used to + глагол описывает привычное состояние или действие в прошлом, которого сейчас уже нет. Focus on — сосредоточиться на.", "What did you use to do?", "Чем ты раньше занимался?", "Did + подлежащее + use to: после did используем use без -d."),
    ("Скажи, что ты начал учить английский, чтобы иметь больше возможностей.", "I started learning English because I want to have more opportunities.", "Start + -ing: started learning. Because вводит причину. Opportunities — возможности.", "What made you start learning English?", "Что побудило тебя начать учить английский?", "What made you — что заставило/побудило; после made используем глагол без to."),
    ("Объясни, что тебе трудно говорить быстро, хотя ты понимаешь простые фразы.", "I find it difficult to speak quickly, although I can understand simple phrases.", "Find it difficult to — считать что-то трудным. Although — хотя; после него идёт противоположная мысль.", "Which part of English do you find most difficult?", "Какая часть английского кажется тебе самой трудной?", "Find ... difficult — считать трудным; most difficult — самый трудный."),
    ("Расскажи, что ты обычно занимаешься английским вечером, когда заканчиваешь работу.", "I usually study English in the evening after I finish work.", "Usually — наречие частоты. After вводит придаточную часть времени; в ней Present Simple может обозначать будущее или обычную последовательность.", "When do you usually have time to study?", "Когда у тебя обычно есть время заниматься?", "When — когда; usually — обычно; have time to — иметь время на."),
    ("Скажи, что если у тебя будет свободное время, ты посмотришь урок на английском.", "If I have some free time, I'll watch an English lesson.", "First Conditional: If + Present Simple, will + глагол. После if не ставим will в этой конструкции.", "What will you do if you have a free evening?", "Что ты сделаешь, если у тебя будет свободный вечер?", "If + Present Simple, will + глагол — реальное возможное условие."),
    ("Объясни, что ты предпочитаешь учиться понемногу каждый день, а не заниматься несколько часов раз в неделю.", "I prefer studying a little every day rather than spending several hours on one lesson a week.", "Prefer + -ing описывает предпочтение. Rather than — вместо того чтобы; spend time doing — тратить время на занятие.", "Do you prefer studying alone or with a teacher?", "Ты предпочитаешь заниматься один или с учителем?", "Prefer A or B — выбор между двумя вариантами."),
    ("Расскажи, что в свободное время ты создаёшь видео, которые помогают людям узнавать новое.", "In my free time, I create videos that help people learn new things.", "That вводит определительное придаточное и относится к videos. Help + человек + глагол без to: help people learn.", "What kind of videos do you enjoy making?", "Какие видео тебе нравится создавать?", "Enjoy + -ing; what kind of — какого типа."),
    ("Скажи, что тебе нравится работать самостоятельно, потому что так легче сосредоточиться.", "I enjoy working independently because it helps me concentrate.", "Enjoy + -ing. Because объясняет причину. It заменяет ситуацию working independently; help + object + verb.", "Do you work better alone or in a team?", "Ты лучше работаешь один или в команде?", "Comparative better — сравнительная форма от well."),
    ("Объясни, что ты не всегда понимаешь носителей языка, когда они говорят слишком быстро.", "I don't always understand native speakers when they speak too quickly.", "Don't always — не всегда. When вводит ситуацию. Too quickly — слишком быстро; quickly — наречие.", "What do you do when people speak too fast?", "Что ты делаешь, когда люди говорят слишком быстро?", "What do you do — вопрос о привычной реакции; when — когда."),
    ("Скажи, что ты уже выучил много полезных слов, но тебе нужно чаще их повторять.", "I've already learned many useful words, but I need to revise them more often.", "Already часто используется с Present Perfect. But противопоставляет результат и необходимость. More often — чаще.", "How do you remember new vocabulary?", "Как ты запоминаешь новые слова?", "How — как; remember — запоминать."),
    ("Расскажи, что на прошлой неделе ты посмотрел английское видео и понял основную идею.", "Last week, I watched a video in English and understood the main idea.", "Last week указывает на завершённое прошлое, поэтому Past Simple: watched, understood. Main idea — основная мысль.", "What did you watch in English recently?", "Что ты недавно смотрел на английском?", "Did + начальная форма глагола: did you watch."),
    ("Объясни, что ты никогда не жил за границей, но хотел бы попробовать.", "I've never lived abroad, but I'd like to experience life in another country.", "Present Perfect с never — жизненный опыт до настоящего момента. Would like to — хотел бы. Experience life — испытать жизнь/пожить.", "Have you ever lived in another country?", "Ты когда-нибудь жил в другой стране?", "Have you ever + past participle спрашивает о жизненном опыте."),
    ("Скажи, что если ты переедешь за границу, тебе придётся привыкнуть к новой культуре.", "If I move abroad, I'll have to get used to a new culture.", "First Conditional. Have to — быть вынужденным/придётся. Get used to + существительное или -ing — привыкнуть к чему-либо.", "What would be the hardest thing about moving abroad?", "Что было бы самым трудным при переезде за границу?", "Would be — условная форма; the hardest — превосходная степень."),
    ("Расскажи, что твоя семья поддерживает тебя, когда ты учишься чему-то новому.", "My family supports me whenever I try to learn something new.", "Supports — окончание -s с he/she/it и существительным в единственном числе. Whenever — всякий раз, когда; try to learn — пытаться учиться.", "Who supports you when things become difficult?", "Кто поддерживает тебя, когда становится трудно?", "Who — кто; become — становиться."),
    ("Скажи, что ты стараешься не бросать начатое, даже если результат приходит не сразу.", "I try not to give up, even when progress takes time.", "Try not to + глагол — стараться не делать. Give up — сдаваться. Even when — даже когда; take time — требовать времени.", "What helps you keep going when learning is difficult?", "Что помогает тебе продолжать, когда учиться трудно?", "Keep going — продолжать; help + object + verb."),
    ("Объясни, что ты хочешь говорить увереннее, чтобы свободно общаться с людьми на работе.", "I want to speak more confidently so that I can communicate freely with people at work.", "Want to + глагол. More confidently — сравнительная степень наречия. So that вводит цель: чтобы.", "Who would you like to communicate with in English?", "С кем ты хотел бы общаться на английском?", "Would like to — хотел бы; communicate with — общаться с."),
    ("Расскажи, что через год ты надеешься понимать фильмы лучше, чем сейчас.", "I hope I'll understand films better in a year than I do now.", "Hope + will для будущего ожидания. Better — сравнительная степень well. Than I do now — чем сейчас.", "What do you hope to achieve by next year?", "Чего ты надеешься достичь к следующему году?", "Hope to achieve — надеяться достичь; by next year — к следующему году.")
])

def get_lesson(situation, subtopic, level):
    pool = CURRICULUM.get((situation, subtopic, level), [])
    # Reject generic filler: exercises must teach a useful, situation-specific phrase.
    reviewed_pool = [
        lesson for lesson in pool
        if "I have a question about" not in lesson[1]
        and "Could you tell me a little more about" not in lesson[1]
    ]
    # Keep every curriculum key usable while generic records are being replaced.
    # Prefer reviewed, situation-specific content; fall back only if no reviewed
    # lesson exists yet for this exact subtopic and level.
    return random.choice(reviewed_pool or pool) if pool else None

def get_dialogue(situation, subtopic, level, lesson=None):
    """Build the dialogue from the exact lesson currently shown in the exercise."""
    if lesson is None:
        lesson = get_lesson(situation, subtopic, level)
    if not lesson:
        return None
    prompt_ru, model_en, grammar, question_en, question_ru, question_note = lesson
    return [
        {"speaker": "Собеседник", "en": question_en, "ru": question_ru},
        {"speaker": "Ты", "en": model_en, "ru": prompt_ru},
    ]


def validate_curriculum():
    """Return structural issues without silently filling missing content."""
    issues = []
    for key, lessons in CURRICULUM.items():
        if len(key) != 3 or key[2] not in ("A1", "A2"):
            issues.append(f"Invalid key: {key!r}")
        if not lessons:
            issues.append(f"Empty lesson pool: {key!r}")
        for index, lesson in enumerate(lessons):
            if len(lesson) != 6 or not all(isinstance(value, str) and value.strip() for value in lesson):
                issues.append(f"Invalid lesson fields: {key!r}, item {index}")
    return issues


def curriculum_coverage():
    return {
        "total_keys": len(CURRICULUM),
        "a1_keys": sum(1 for key in CURRICULUM if key[2] == "A1"),
        "a2_keys": sum(1 for key in CURRICULUM if key[2] == "A2"),
        "lesson_count": sum(len(items) for items in CURRICULUM.values()),
        "issues": validate_curriculum(),
    }
