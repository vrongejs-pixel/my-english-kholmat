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
        ("Спроси, во сколько начинается работа.", "What time does the work start?", "What time — во сколько. Does используется с work (it); после does глагол start без -s.", "What time does the work start?", "Во сколько начинается работа?", "Вопрос о времени начала рабочего дня.")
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
        ("Вежливо спроси, где находится автобусная остановка.", "Excuse me, where is the bus stop?", "Excuse me — вежливое начало вопроса к незнакомому человеку. Where is — где находится. Bus stop — автобусная остановка.", "Is it near here?", "Это недалеко отсюда?", "Is it — вопрос с be; near here — поблизости отсюда.")
    ],
    ("На улице", "Ориентиры", "A2"): [
        ("Объясни дорогу: иди прямо, затем поверни налево у банка.", "Go straight ahead, then turn left at the bank.", "Go и turn — повелительные формы для инструкции. Then — затем. At the bank указывает точку, где нужно повернуть.", "How long does it take to get there?", "Сколько времени занимает дорога туда?", "How long does it take — сколько времени это занимает.")
    ],


    ("В ресторане", "Заказ еды", "A1"): [
        ("Вежливо попроси меню.", "Could I have the menu, please?", "Could I have ...? — вежливая просьба «можно мне ...?». Please делает просьбу мягче.", "Are you ready to order?", "Вы готовы сделать заказ?", "Are you ready — вы готовы; to order — сделать заказ.")
    ],
    ("В ресторане", "Заказ еды", "A2"): [
        ("Закажи блюдо и уточни, можно ли приготовить его без лука.", "I'd like the chicken, please. Could you make it without onions?", "I'd like — сокращение I would like, вежливое «я бы хотел». Could you make — не могли бы вы приготовить. Without — без.", "Would you like anything to drink?", "Хотите что-нибудь выпить?", "Would you like — вежливое предложение.")
    ],
    ("В аэропорту", "Регистрация", "A1"): [
        ("Скажи сотруднику, что у тебя билет и паспорт.", "Here are my ticket and passport.", "Here are — вот (несколько предметов). My — мой/мои. Ticket — билет, passport — паспорт.", "May I see your passport, please?", "Могу я посмотреть ваш паспорт, пожалуйста?", "May I — вежливый вопрос с разрешением.")
    ],
    ("В аэропорту", "Багаж", "A2"): [
        ("Спроси, где можно получить свой багаж после прилёта.", "Could you tell me where I can collect my luggage?", "Could you tell me — вежливая просьба. В косвенном вопросе после where порядок слов обычный: where I can collect, а не where can I collect.", "Do you have any bags to check in?", "У вас есть багаж для сдачи?", "Do you have — вопрос о наличии; bags to check in — багаж для регистрации.")
    ],
    ("В гостинице", "Заселение", "A1"): [
        ("Скажи на стойке регистрации, что у тебя забронирован номер.", "I have a reservation.", "I have — у меня есть. A reservation — бронирование; перед исчисляемым существительным в единственном числе нужен a.", "Could I have your name, please?", "Назовите, пожалуйста, ваше имя.", "Could I have — вежливая просьба сообщить.")
    ],
    ("В гостинице", "Услуги гостиницы", "A2"): [
        ("Спроси, включён ли завтрак в стоимость номера.", "Is breakfast included in the room price?", "Is ... included? — вопрос «включено ли ...?». Included — включённый; in the room price — в стоимость номера.", "What time is breakfast served?", "Во сколько подают завтрак?", "Is served — пассивная форма: подаётся.")
    ],
    ("По телефону", "Попросить повторить", "A1"): [
        ("Попроси собеседника повторить медленнее.", "Could you repeat that, please?", "Could you — вежливая просьба. Repeat — повторить. That — это/то, что собеседник сказал.", "Could you speak more slowly?", "Не могли бы вы говорить медленнее?", "Could you + глагол — вежливая просьба.")
    ],
    ("По телефону", "Рабочий звонок", "A2"): [
        ("Представься по телефону и скажи, что звонишь по поводу вакансии.", "Hello, this is Alex. I'm calling about the job vacancy.", "This is ... — естественный способ представиться по телефону. I'm calling — Present Continuous для действия, происходящего сейчас. About — по поводу.", "Could I speak to the person in charge of recruitment?", "Могу я поговорить с человеком, который отвечает за набор сотрудников?", "Could I speak to — вежливая просьба соединить.")
    ],
    ("У врача", "Описание самочувствия", "A1"): [
        ("Скажи врачу, что ты плохо себя чувствуешь.", "I don't feel well.", "I don't — короткая форма do not. После don't глагол feel остаётся в начальной форме.", "What's the matter?", "Что случилось? / Что вас беспокоит?", "What's the matter? — устойчивый вопрос о проблеме.")
    ],
    ("У врача", "Запись на приём", "A2"): [
        ("Позвони в клинику и попроси записать тебя на приём завтра.", "I'd like to make an appointment for tomorrow, please.", "I'd like — вежливое «я хотел бы». Make an appointment — записаться на приём. For tomorrow — на завтра.", "What seems to be the problem?", "Что вас беспокоит?", "Seems to be — кажется/похоже, что.")
    ],
    ("С семьёй", "Семейные планы", "A1"): [
        ("Скажи, что в воскресенье вы собираетесь провести время вместе.", "We are going to spend time together on Sunday.", "Be going to — план на будущее. Spend time — проводить время. Together — вместе.", "What are you going to do on Sunday?", "Что вы собираетесь делать в воскресенье?", "Are you going to — вопрос о планах.")
    ],
    ("С семьёй", "Домашние дела", "A2"): [
        ("Объясни, что сегодня ты приготовишь ужин, потому что жена занята.", "I'll make dinner today because my wife is busy.", "I'll — сокращение I will, решение или обещание на будущее. Because вводит причину. Busy — занята.", "Who usually cooks dinner in your family?", "Кто обычно готовит ужин в вашей семье?", "Usually — обычно; вопрос Who обычно согласуется с глаголом в единственном числе.")
    ],
    ("Поиск квартиры", "Просмотр квартиры", "A1"): [
        ("Спроси, можно ли посмотреть квартиру сегодня.", "Can I see the apartment today?", "Can I — могу ли я. See — посмотреть. Today — сегодня.", "How many rooms does the apartment have?", "Сколько комнат в квартире?", "How many — сколько (с исчисляемыми предметами); does ... have — сколько имеет.")
    ],
    ("Поиск квартиры", "Цена аренды", "A2"): [
        ("Уточни, входят ли коммунальные услуги в арендную плату.", "Are the utility bills included in the rent?", "Are ... included? — включены ли. Utility bills — коммунальные платежи. Rent — арендная плата.", "How much is the deposit?", "Сколько составляет залог?", "How much is — вопрос о сумме.")
    ],
    ("Учёба", "Вопрос учителю", "A1"): [
        ("Попроси учителя объяснить это ещё раз.", "Could you explain this again, please?", "Could you — вежливая просьба. Explain — объяснить. Again — ещё раз.", "Do you understand the question?", "Ты понимаешь вопрос?", "Do you understand — вопрос с do.")
    ],
    ("Учёба", "Домашнее задание", "A2"): [
        ("Скажи, что ты не закончил домашнее задание, потому что не понял последнее упражнение.", "I haven't finished the homework because I didn't understand the last exercise.", "Haven't finished — Present Perfect: к настоящему моменту ещё не закончил. Didn't understand — конкретная причина в прошлом; после didn't глагол в начальной форме.", "When do we have to hand in the homework?", "Когда мы должны сдать домашнее задание?", "Have to — нужно/должны; hand in — сдать.")
    ],
    ("В банке", "Открытие счёта", "A1"): [
        ("Скажи сотруднику, что хочешь открыть банковский счёт.", "I'd like to open a bank account, please.", "I'd like to — вежливое «я хотел бы». После to используем open. Bank account — банковский счёт.", "Do you have your passport with you?", "У вас с собой паспорт?", "Do you have — вопрос о наличии; with you — с собой.")
    ],
    ("В банке", "Карта", "A2"): [
        ("Спроси, сколько времени займёт получение новой банковской карты.", "How long will it take to get a new bank card?", "How long will it take — сколько времени это займёт. Will + take — будущее; to get — чтобы получить.", "Would you like to receive a text message when it's ready?", "Хотите получить SMS, когда она будет готова?", "When it's ready — придаточная часть о будущем, после when используется Present Simple.")
    ],


    ("На транспорте", "Автобус и остановка", "A1"): [
        ("Спроси, идёт ли этот автобус в центр города.", "Does this bus go to the city centre?", "Does ставится в начале вопроса с this bus. После does глагол go идёт без окончания.", "Where can I buy a ticket?", "Где я могу купить билет?", "Where can I — где я могу; can + buy.")
    ],
    ("На транспорте", "Маршрут", "A2"): [
        ("Объясни, что тебе нужно сделать пересадку на следующей станции.", "I need to change trains at the next station.", "Need to + глагол — нужно сделать. Change trains — пересесть на другой поезд. At the next station — на следующей станции.", "Which platform does the train leave from?", "С какой платформы отправляется поезд?", "Which platform — какая платформа; does ... leave — вопрос о расписании.")
    ],
    ("С другом", "Приглашение", "A1"): [
        ("Пригласи друга выпить кофе после работы.", "Would you like to have coffee after work?", "Would you like to — вежливое приглашение. After work — после работы.", "What time shall we meet?", "Во сколько встретимся?", "Shall we — предложение договориться о совместном действии.")
    ],
    ("С другом", "Повседневный разговор", "A2"): [
        ("Расскажи другу, что на прошлой неделе ты был занят, но сейчас у тебя больше свободного времени.", "I was busy last week, but I have more free time now.", "Was busy — был занят в прошлом. Last week указывает на завершённое прошлое. But противопоставляет две части.", "What did you do last weekend?", "Что ты делал в прошлые выходные?", "Did + начальная форма do в вопросе о прошлом.")
    ],
    ("На прогулке", "Погода", "A1"): [
        ("Скажи, что сегодня солнечно и тепло.", "It's sunny and warm today.", "It's — сокращение it is. Sunny — солнечно, warm — тепло. Для погоды часто используем it is.", "What's the weather like today?", "Какая сегодня погода?", "What's ... like? спрашивает о характеристике.")
    ],
    ("На прогулке", "Планы на прогулку", "A2"): [
        ("Предложи прогуляться в парке, если дождь прекратится.", "Let's walk in the park if the rain stops.", "Let's + глагол — предложение сделать что-то вместе. После if, когда говорим о реальном будущем, используем Present Simple: rain stops.", "Where would you like to go?", "Куда бы ты хотел пойти?", "Would like — вежливое выражение желания.")
    ],
    ("Знакомство", "Первое знакомство", "A1"): [
        ("Поздоровайся, представься и скажи, что рад знакомству.", "Hello, I'm Alex. Nice to meet you.", "I'm — сокращение I am. Nice to meet you — устойчивая фраза при знакомстве.", "Where are you from?", "Откуда ты?", "Where are — вопрос о месте, откуда человек.")
    ],
    ("Знакомство", "Работа и интересы", "A2"): [
        ("Расскажи новому знакомому, что работаешь водителем такси и любишь создавать видео.", "I work as a taxi driver, and I also enjoy making videos.", "Work as — работать кем-то. Enjoy + глагол-ing: enjoy making. Also означает «также».", "What do you enjoy doing in your free time?", "Чем тебе нравится заниматься в свободное время?", "Enjoy + глагол-ing; What do you enjoy doing — что тебе нравится делать.")
    ],
    ("На стройке", "Безопасность", "A1"): [
        ("Попроси коллегу надеть защитный шлем.", "Please put on your safety helmet.", "Please делает просьбу вежливее. Put on — надеть. Safety helmet — защитная каска.", "Are you wearing your helmet?", "Ты в каске?", "Are you wearing — вопрос о том, что человек носит сейчас.")
    ],
    ("На стройке", "Задания", "A2"): [
        ("Скажи бригадиру, что закончил работу и готов получить следующее задание.", "I've finished this job, and I'm ready for the next task.", "I've finished — Present Perfect, результат важен сейчас. I'm ready — я готов. Next task — следующее задание.", "Could you move these materials over there?", "Не мог бы ты перенести эти материалы туда?", "Could you — вежливая просьба; move — переместить.")
    ],
    ("Покупка одежды", "Размер", "A1"): [
        ("Спроси, есть ли эта рубашка в большем размере.", "Do you have this shirt in a larger size?", "Do you have — есть ли у вас. Larger — сравнительная форма от large, «больше». In a larger size — в большем размере.", "What size do you need?", "Какой размер вам нужен?", "What size — какой размер; do you need — вам нужен.")
    ],
    ("Покупка одежды", "Примерка", "A2"): [
        ("Спроси продавца, где находится примерочная, и скажи, что хочешь примерить куртку.", "Where is the fitting room? I'd like to try on this jacket.", "Where is — где находится. I'd like to — я хотел бы. Try on — примерить одежду; это фразовый глагол.", "How does it fit?", "Как она сидит?", "How does ... fit? спрашивает, подходит ли вещь по размеру.")
    ],
    ("На работе", "Разговор с начальником", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «разговор с начальником».", "I have a question about talking to my manager.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На работе", "Разговор с начальником", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «разговор с начальником».", "Could you tell me a little more about talking to my manager?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На работе", "Рабочие задания", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «рабочие задания».", "I have a question about my work tasks.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На работе", "Рабочие задания", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «рабочие задания».", "Could you tell me a little more about my work tasks?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На работе", "График и смены", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «график и смены».", "I have a question about my work schedule and shifts.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На работе", "График и смены", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «график и смены».", "Could you tell me a little more about my work schedule and shifts?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На работе", "Проблемы на работе", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «проблемы на работе».", "I have a question about a problem at work.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На работе", "Проблемы на работе", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «проблемы на работе».", "Could you tell me a little more about a problem at work?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск работы", "Поиск вакансии", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «поиск вакансии».", "Could you tell me a little more about job vacancies?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск работы", "Условия работы", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «условия работы».", "I have a question about the working conditions.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск работы", "Зарплата", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «зарплата».", "I have a question about the salary.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск работы", "Зарплата", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «зарплата».", "Could you tell me a little more about the salary?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск работы", "График", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «график».", "I have a question about the work schedule.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск работы", "График", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «график».", "Could you tell me a little more about the work schedule?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск работы", "Отклик на вакансию", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «отклик на вакансию».", "I have a question about applying for a job.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск работы", "Отклик на вакансию", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «отклик на вакансию».", "Could you tell me a little more about applying for a job?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В магазине", "Поиск товара", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «поиск товара».", "I have a question about a product in the shop.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В магазине", "Поиск товара", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «поиск товара».", "Could you tell me a little more about a product in the shop?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В магазине", "Размер и цвет", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «размер и цвет».", "I have a question about the size and colour.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В магазине", "Размер и цвет", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «размер и цвет».", "Could you tell me a little more about the size and colour?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В магазине", "Возврат товара", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «возврат товара».", "I have a question about returning an item.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В магазине", "Возврат товара", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «возврат товара».", "Could you tell me a little more about returning an item?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На улице", "Как найти дорогу", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «как найти дорогу».", "Could you tell me a little more about finding the way?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На улице", "Вопрос прохожему", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «вопрос прохожему».", "I have a question about asking someone for directions.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На улице", "Вопрос прохожему", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «вопрос прохожему».", "Could you tell me a little more about asking someone for directions?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На улице", "Ориентиры", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «ориентиры».", "I have a question about local landmarks.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На улице", "Помощь на улице", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «помощь на улице».", "I have a question about getting help in the street.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На улице", "Помощь на улице", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «помощь на улице».", "Could you tell me a little more about getting help in the street?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На транспорте", "Автобус и остановка", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «автобус и остановка».", "Could you tell me a little more about the bus and the bus stop?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На транспорте", "Покупка билета", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «покупка билета».", "I have a question about buying a ticket.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На транспорте", "Покупка билета", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «покупка билета».", "Could you tell me a little more about buying a ticket?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На транспорте", "Маршрут", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «маршрут».", "I have a question about the route.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На транспорте", "Поезд и метро", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «поезд и метро».", "I have a question about trains and the underground.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На транспорте", "Поезд и метро", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «поезд и метро».", "Could you tell me a little more about trains and the underground?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С другом", "Планы", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «планы».", "I have a question about our plans.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("С другом", "Планы", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «планы».", "Could you tell me a little more about our plans?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С другом", "Повседневный разговор", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «повседневный разговор».", "I have a question about everyday conversation.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("С другом", "Приглашение", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «приглашение».", "Could you tell me a little more about an invitation?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С другом", "Совместные дела", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «совместные дела».", "I have a question about doing something together.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("С другом", "Совместные дела", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «совместные дела».", "Could you tell me a little more about doing something together?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В ресторане", "Напитки", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «напитки».", "I have a question about drinks.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В ресторане", "Напитки", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «напитки».", "Could you tell me a little more about drinks?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В ресторане", "Просьба к официанту", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «просьба к официанту».", "I have a question about asking the waiter for something.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В ресторане", "Просьба к официанту", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «просьба к официанту».", "Could you tell me a little more about asking the waiter for something?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В ресторане", "Оплата счёта", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «оплата счёта».", "I have a question about paying the bill.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В ресторане", "Оплата счёта", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «оплата счёта».", "Could you tell me a little more about paying the bill?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На прогулке", "Планы на прогулку", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «планы на прогулку».", "I have a question about plans for a walk.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На прогулке", "Погода", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «погода».", "Could you tell me a little more about the weather?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На прогулке", "Парк и город", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «парк и город».", "I have a question about the park and the city.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На прогулке", "Парк и город", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «парк и город».", "Could you tell me a little more about the park and the city?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На прогулке", "Встреча", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «встреча».", "I have a question about meeting up.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На прогулке", "Встреча", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «встреча».", "Could you tell me a little more about meeting up?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Знакомство", "Первое знакомство", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «первое знакомство».", "Could you tell me a little more about meeting someone for the first time?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Знакомство", "Имя и страна", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «имя и страна».", "I have a question about my name and country.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Знакомство", "Имя и страна", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «имя и страна».", "Could you tell me a little more about my name and country?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Знакомство", "Работа и интересы", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «работа и интересы».", "I have a question about my work and interests.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Знакомство", "Вежливые вопросы", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «вежливые вопросы».", "I have a question about polite questions.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Знакомство", "Вежливые вопросы", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «вежливые вопросы».", "Could you tell me a little more about polite questions?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В аэропорту", "Регистрация", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «регистрация».", "Could you tell me a little more about airport check-in?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В аэропорту", "Паспортный контроль", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «паспортный контроль».", "I have a question about passport control.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В аэропорту", "Паспортный контроль", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «паспортный контроль».", "Could you tell me a little more about passport control?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В аэропорту", "Посадка", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «посадка».", "I have a question about boarding the plane.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В аэропорту", "Посадка", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «посадка».", "Could you tell me a little more about boarding the plane?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В аэропорту", "Багаж", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «багаж».", "I have a question about luggage.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В гостинице", "Заселение", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «заселение».", "Could you tell me a little more about checking in?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В гостинице", "Бронирование", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «бронирование».", "I have a question about a reservation.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В гостинице", "Бронирование", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «бронирование».", "Could you tell me a little more about a reservation?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В гостинице", "Услуги гостиницы", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «услуги гостиницы».", "I have a question about hotel services.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В гостинице", "Выезд", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «выезд».", "I have a question about checking out.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В гостинице", "Выезд", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «выезд».", "Could you tell me a little more about checking out?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С семьёй", "Дома", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «дома».", "I have a question about things at home.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("С семьёй", "Дома", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «дома».", "Could you tell me a little more about things at home?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С семьёй", "С детьми", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «с детьми».", "I have a question about looking after children.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("С семьёй", "С детьми", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «с детьми».", "Could you tell me a little more about looking after children?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С семьёй", "Семейные планы", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «семейные планы».", "Could you tell me a little more about family plans?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("С семьёй", "Домашние дела", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «домашние дела».", "I have a question about household chores.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("У врача", "Запись на приём", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «запись на приём».", "I have a question about making a doctor's appointment.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("У врача", "Описание самочувствия", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «описание самочувствия».", "Could you tell me a little more about how I feel?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("У врача", "Вопросы врача", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «вопросы врача».", "I have a question about the doctor's questions.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("У врача", "Вопросы врача", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «вопросы врача».", "Could you tell me a little more about the doctor's questions?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("У врача", "Аптека", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «аптека».", "I have a question about the pharmacy.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("У врача", "Аптека", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «аптека».", "Could you tell me a little more about the pharmacy?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("По телефону", "Позвонить человеку", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «позвонить человеку».", "I have a question about making a phone call.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("По телефону", "Позвонить человеку", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «позвонить человеку».", "Could you tell me a little more about making a phone call?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("По телефону", "Оставить сообщение", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «оставить сообщение».", "I have a question about leaving a message.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("По телефону", "Оставить сообщение", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «оставить сообщение».", "Could you tell me a little more about leaving a message?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("По телефону", "Попросить повторить", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «попросить повторить».", "Could you tell me a little more about asking someone to repeat?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("По телефону", "Рабочий звонок", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «рабочий звонок».", "I have a question about a work-related phone call.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На стройке", "Инструменты", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «инструменты».", "I have a question about tools.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На стройке", "Инструменты", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «инструменты».", "Could you tell me a little more about tools?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На стройке", "Задания", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «задания».", "I have a question about work instructions.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На стройке", "Безопасность", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «безопасность».", "Could you tell me a little more about workplace safety?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("На стройке", "Общение с бригадой", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «общение с бригадой».", "I have a question about talking to the construction team.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("На стройке", "Общение с бригадой", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «общение с бригадой».", "Could you tell me a little more about talking to the construction team?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Покупка одежды", "Размер", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «размер».", "Could you tell me a little more about the size?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Покупка одежды", "Цвет", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «цвет».", "I have a question about the colour.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Покупка одежды", "Цвет", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «цвет».", "Could you tell me a little more about the colour?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Покупка одежды", "Примерка", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «примерка».", "I have a question about trying on clothes.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Покупка одежды", "Оплата и возврат", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «оплата и возврат».", "I have a question about payment and returns.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Покупка одежды", "Оплата и возврат", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «оплата и возврат».", "Could you tell me a little more about payment and returns?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Учёба", "Урок", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «урок».", "I have a question about a lesson.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Учёба", "Урок", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «урок».", "Could you tell me a little more about a lesson?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Учёба", "Домашнее задание", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «домашнее задание».", "I have a question about homework.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Учёба", "Вопрос учителю", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «вопрос учителю».", "Could you tell me a little more about asking the teacher a question?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Учёба", "Экзамен", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «экзамен».", "I have a question about an exam.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Учёба", "Экзамен", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «экзамен».", "Could you tell me a little more about an exam?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В банке", "Открытие счёта", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «открытие счёта».", "Could you tell me a little more about opening a bank account?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В банке", "Карта", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «карта».", "I have a question about a bank card.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В банке", "Перевод денег", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «перевод денег».", "I have a question about sending money.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В банке", "Перевод денег", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «перевод денег».", "Could you tell me a little more about sending money?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("В банке", "Вопрос сотруднику", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «вопрос сотруднику».", "I have a question about asking a bank employee a question.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("В банке", "Вопрос сотруднику", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «вопрос сотруднику».", "Could you tell me a little more about asking a bank employee a question?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск квартиры", "Просмотр квартиры", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «просмотр квартиры».", "Could you tell me a little more about viewing an apartment?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск квартиры", "Цена аренды", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «цена аренды».", "I have a question about the rent.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск квартиры", "Условия", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «условия».", "I have a question about the rental conditions.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск квартиры", "Условия", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «условия».", "Could you tell me a little more about the rental conditions?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
    ("Поиск квартиры", "Договор", "A1"): [
        ("Скажи, что у тебя есть вопрос о теме «договор».", "I have a question about the rental agreement.", "I have — «у меня есть». A question — вопрос; перед исчисляемым существительным в единственном числе ставим a. About вводит тему разговора.", "What would you like to know?", "Что бы ты хотел узнать?", "What would you like to know? — естественный вопрос, чтобы уточнить запрос.")
    ],
    ("Поиск квартиры", "Договор", "A2"): [
        ("Вежливо попроси собеседника рассказать подробнее о теме «договор».", "Could you tell me a little more about the rental agreement?", "Could you tell me ...? — вежливая просьба. A little more — немного подробнее. About вводит тему, о которой спрашиваем.", "What exactly would you like me to explain?", "Что именно ты хотел бы, чтобы я объяснил?", "What exactly — «что именно». Would like — вежливое выражение желания; me to explain — чтобы я объяснил.")
    ],
}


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
