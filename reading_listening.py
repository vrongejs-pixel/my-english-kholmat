import streamlit as st


READING = {
    "A1": {
        "История": {
            "A Busy Morning": {
                "text": "Tom gets up at seven o'clock. He makes breakfast and drinks a cup of tea. Then he takes the bus to work. He works in a small shop. In the evening, he comes home and studies English for twenty minutes.",
                "translation": "Том встаёт в семь часов. Он готовит завтрак и пьёт чашку чая. Затем он едет на работу на автобусе. Он работает в небольшом магазине. Вечером он возвращается домой и занимается английским двадцать минут.",
                "vocabulary": [("get up","вставать"),("make breakfast","готовить завтрак"),("a cup of tea","чашка чая"),("take the bus","ехать на автобусе"),("come home","возвращаться домой"),("in the evening","вечером")],
                "questions": [("What time does Tom get up?",["At seven","At eight","At nine"],"At seven","В тексте сказано: at seven o'clock."),("Where does Tom work?",["In a school","In a small shop","At a hospital"],"In a small shop","Он работает в небольшом магазине.")]
            }
        },
        "Диалог": {
            "At a Coffee Shop": {
                "dialogue": [("Customer","Hello. Can I have a tea, please?","Здравствуйте. Можно мне чай, пожалуйста?"),("Server","Of course. Would you like milk?","Конечно. Хотите молоко?"),("Customer","No, thank you. How much is it?","Нет, спасибо. Сколько это стоит?"),("Server","It's two pounds.","Два фунта."),("Customer","Here you are. Thank you.","Вот, пожалуйста. Спасибо."),("Server","You're welcome. Have a nice day!","Пожалуйста. Хорошего дня!")],
                "vocabulary": [("Can I have...?","Можно мне...?"),("Would you like...?","Хотите...?"),("How much is it?","Сколько это стоит?"),("Here you are.","Вот, пожалуйста."),("You're welcome.","Пожалуйста / не за что.")]
            }
        }
    },
    "A2": {
        "История": {
            "A New Job": {
                "text": "Last month, Maria started a new job at a hotel. On her first day, she arrived early because she wanted to meet her manager. Her colleagues showed her the reception desk and explained the daily tasks. At first, she felt nervous, but everyone was friendly. After a week, she knew the routine and felt more confident.",
                "translation": "В прошлом месяце Мария начала новую работу в гостинице. В первый день она пришла рано, потому что хотела познакомиться с управляющим. Коллеги показали ей стойку регистрации и объяснили ежедневные задачи. Сначала она нервничала, но все были дружелюбны. Через неделю она уже знала распорядок и чувствовала себя увереннее.",
                "vocabulary": [("start a new job","начать новую работу"),("arrive early","прийти рано"),("manager","управляющий"),("daily tasks","ежедневные задачи"),("at first","сначала"),("feel confident","чувствовать уверенность")],
                "questions": [("Why did Maria arrive early?",["To meet her manager","To have breakfast","To leave early"],"To meet her manager","Она хотела познакомиться с управляющим."),("How did she feel after a week?",["More nervous","More confident","Angry"],"More confident","Через неделю она чувствовала себя увереннее.")]
            }
        },
        "Диалог": {
            "Arranging a Meeting": {
                "dialogue": [("Anna","Are you free tomorrow afternoon?","Ты свободен завтра днём?"),("Ben","I think so. What do you have in mind?","Думаю, да. Что ты предлагаешь?"),("Anna","We could meet at the library and practise English.","Мы могли бы встретиться в библиотеке и попрактиковать английский."),("Ben","That sounds useful. What time shall we meet?","Звучит полезно. Во сколько встретимся?"),("Anna","How about half past three?","Как насчёт половины четвёртого?"),("Ben","Perfect. See you there.","Отлично. До встречи там.")],
                "vocabulary": [("Are you free?","Ты свободен?"),("What do you have in mind?","Что ты предлагаешь?"),("We could...","Мы могли бы..."),("How about...?","Как насчёт...?"),("See you there.","Увидимся там.")]
            }
        }
    },
    "B1": {
        "История": {
            "A Difficult Decision": {
                "text": "When Daniel was offered a better-paid job in another city, he did not accept it immediately. The salary was attractive, but moving would mean leaving his family and starting again somewhere unfamiliar. He made a list of advantages and disadvantages, spoke to his wife, and asked the employer several questions about the working hours. In the end, he negotiated a flexible schedule. That made the opportunity much more realistic, so he decided to take it.",
                "translation": "Когда Дэниелу предложили лучше оплачиваемую работу в другом городе, он не согласился сразу. Зарплата была привлекательной, но переезд означал бы, что ему придётся оставить семью и начать всё заново в незнакомом месте. Он составил список плюсов и минусов, поговорил с женой и задал работодателю несколько вопросов о рабочем графике. В итоге он договорился о гибком расписании. Это сделало предложение гораздо более реальным, поэтому он решил его принять.",
                "vocabulary": [("be offered","получить предложение"),("better-paid","лучше оплачиваемый"),("attractive","привлекательный"),("advantages and disadvantages","преимущества и недостатки"),("working hours","рабочие часы / график"),("negotiate","вести переговоры / договариваться"),("flexible schedule","гибкий график"),("in the end","в итоге")],
                "questions": [("Why didn't Daniel accept immediately?",["The salary was too low","Moving involved personal sacrifices","He disliked the employer"],"Moving involved personal sacrifices","Его беспокоили переезд и разлука с семьёй."),("What helped him accept the offer?",["A flexible schedule","A free car","A shorter interview"],"A flexible schedule","Он договорился о гибком графике.")]
            }
        },
        "Диалог": {
            "Discussing a Work Problem": {
                "dialogue": [("Maya","I've noticed that we're missing deadlines more often.","Я заметила, что мы всё чаще не укладываемся в сроки."),("Leo","I agree. I think the main issue is how tasks are assigned.","Согласен. Думаю, главная проблема — распределение задач."),("Maya","Perhaps we should review the process before taking on new projects.","Возможно, нам стоит пересмотреть процесс, прежде чем брать новые проекты."),("Leo","That makes sense. We could also set clearer priorities.","Звучит разумно. Мы также могли бы яснее расставить приоритеты."),("Maya","I'll prepare a few suggestions for our meeting.","Я подготовлю несколько предложений к нашей встрече."),("Leo","Great. Let's discuss them with the manager on Friday.","Отлично. Давай обсудим их с руководителем в пятницу.")],
                "vocabulary": [("I've noticed that...","Я заметил(а), что..."),("miss a deadline","не уложиться в срок"),("main issue","главная проблема"),("review the process","пересмотреть процесс"),("take on a project","взять проект"),("set priorities","расставить приоритеты")]
            }
        }
    },
    "B2": {
        "История": {
            "Learning to Adapt": {
                "text": "For years, the company had relied on a familiar routine, and most employees were comfortable with it. However, when a new system was introduced, the initial reaction was mixed. Some people welcomed the opportunity to work more efficiently, while others worried that they would struggle to keep up. Rather than insisting that everyone adapt overnight, the manager arranged practical training and invited staff to raise concerns. Gradually, confidence improved. The experience showed that successful change depends not only on the quality of a new idea but also on how people are supported while putting it into practice.",
                "translation": "Годами компания полагалась на привычный порядок работы, и большинство сотрудников чувствовали себя в нём комфортно. Однако после внедрения новой системы реакция сначала была неоднозначной. Одни приветствовали возможность работать эффективнее, другие опасались, что не смогут поспевать за изменениями. Вместо того чтобы требовать от всех мгновенно приспособиться, руководитель организовал практическое обучение и предложил сотрудникам высказать опасения. Постепенно уверенность выросла. Этот опыт показал, что успех перемен зависит не только от качества новой идеи, но и от того, какую поддержку получают люди при её внедрении.",
                "vocabulary": [("rely on","полагаться на"),("initial reaction","первоначальная реакция"),("mixed","неоднозначный"),("keep up","успевать / не отставать"),("insist","настаивать"),("raise concerns","высказать опасения"),("gradually","постепенно"),("put into practice","внедрять на практике")],
                "questions": [("Why was the reaction to the new system mixed?",["People had different expectations and concerns","The system was cancelled","Nobody received training"],"People had different expectations and concerns","Одни видели преимущества, другие опасались трудностей."),("What does the text suggest about successful change?",["It happens automatically","It requires support as well as a good idea","It should happen overnight"],"It requires support as well as a good idea","Нужны и хорошая идея, и поддержка людей.")]
            }
        },
        "Диалог": {
            "Giving a Balanced Opinion": {
                "dialogue": [("Nora","I can see why the proposal is appealing, especially in terms of cost.","Я понимаю, почему это предложение привлекательно, особенно с точки зрения затрат."),("James","True, although I'm not entirely convinced that we've considered the long-term impact.","Верно, хотя я не совсем убеждён, что мы учли долгосрочные последствия."),("Nora","That's a fair point. What would you suggest instead?","Справедливое замечание. Что бы ты предложил вместо этого?"),("James","I'd favour a short trial period before making a permanent decision.","Я бы предпочёл короткий пробный период, прежде чем принимать окончательное решение."),("Nora","That would allow us to gather evidence rather than rely on assumptions.","Это позволило бы нам собрать факты, а не полагаться на предположения."),("James","Exactly. We could then assess whether the benefits justify the expense.","Именно. Тогда мы смогли бы оценить, оправдывают ли преимущества расходы.")],
                "vocabulary": [("I can see why...","Я понимаю, почему..."),("in terms of","с точки зрения"),("not entirely convinced","не совсем убеждён"),("long-term impact","долгосрочное влияние"),("a fair point","справедливое замечание"),("trial period","пробный период"),("rely on assumptions","полагаться на предположения"),("justify the expense","оправдать расходы")]
            }
        }
    }
}


READING["B1"]["История"].update({
    "When the Last Train Left": {
        "text": "For nearly ten years, Daniel had worked in the same factory. He knew every machine, every colleague and almost every problem that could happen during a night shift. The job was not exciting, but it paid the bills, and Daniel had never seriously thought about doing anything else.\n\nOne cold evening, his manager called everyone into the meeting room. The factory was losing money, he explained, and the owners had decided to close it at the end of the month. Some workers became angry. Others sat in silence. Daniel looked at the floor. He had two children, a mortgage and very little money saved.\n\nOn his way home, he missed the usual bus. The next one would not arrive for forty minutes, so he walked to the railway station. While he was waiting, he noticed an advertisement on the wall: a local college was offering free evening courses in computer maintenance. The course started the following week.\n\nDaniel almost laughed. He had left school many years earlier and had never been confident with computers. Still, he took a photograph of the advertisement. At home, he told his wife about the factory and the course. She listened carefully and then said, 'You always tell the children that it is never too late to learn. Perhaps now you should listen to your own advice.'\n\nThe next morning, Daniel visited the college. The receptionist explained that the course was free, but students had to attend three evenings a week and complete practical tasks. Daniel worried about finding the time. His wife offered to change their evening routine, and his older son promised to help with the housework.\n\nThe first weeks were difficult. Daniel struggled with technical words and sometimes felt embarrassed when younger students finished their tasks before him. He thought about giving up more than once. But each evening he learned something new, and slowly the machines and computer systems began to make sense.\n\nThree months later, the factory closed. Daniel received his final salary and a small payment, but he did not feel completely lost. He had completed the course and passed the final assessment. A local repair company invited him for an interview. The manager was interested not in Daniel's age, but in his practical experience and willingness to learn.\n\nWhen Daniel received the job offer, he took the last train home. This time, he was not travelling home worried about the future. He was carrying a new beginning.",
        "translation": "Почти десять лет Дэниел проработал на одном и том же заводе. Он знал каждый станок, каждого коллегу и почти все проблемы, которые могли возникнуть во время ночной смены. Работа не была интересной, но она позволяла оплачивать счета, и Дэниел никогда всерьёз не думал о том, чтобы заниматься чем-то другим.\n\nОднажды холодным вечером начальник собрал всех в комнате для совещаний. Он объяснил, что завод теряет деньги и владельцы решили закрыть его в конце месяца. Некоторые рабочие рассердились. Другие молча сидели. Дэниел опустил глаза. У него было двое детей, ипотека и совсем немного сбережений.\n\nПо дороге домой он опоздал на привычный автобус. Следующий должен был прийти только через сорок минут, поэтому он пошёл на железнодорожную станцию. Пока он ждал, его внимание привлекло объявление на стене: местный колледж предлагал бесплатные вечерние курсы по обслуживанию компьютеров. Занятия начинались на следующей неделе.\n\nДэниел чуть не рассмеялся. Он окончил школу много лет назад и никогда не чувствовал себя уверенно за компьютером. И всё же он сфотографировал объявление. Дома он рассказал жене о заводе и курсах. Она внимательно выслушала его и сказала: «Ты всегда говоришь детям, что учиться никогда не поздно. Может быть, теперь тебе самому стоит прислушаться к собственному совету».\n\nНа следующее утро Дэниел пришёл в колледж. Администратор объяснила, что обучение бесплатное, но студентам нужно посещать занятия три вечера в неделю и выполнять практические задания. Дэниел переживал, как найти на это время. Жена предложила изменить их вечерний распорядок, а старший сын пообещал помогать по дому.\n\nПервые недели оказались трудными. Дэниел с трудом запоминал технические слова и иногда смущался, когда молодые студенты выполняли задания быстрее него. Не раз он думал всё бросить. Но каждый вечер он узнавал что-то новое, и постепенно принципы работы машин и компьютерных систем становились понятнее.\n\nЧерез три месяца завод закрылся. Дэниел получил последнюю зарплату и небольшую компенсацию, но не чувствовал себя совершенно потерянным. Он закончил курс и успешно сдал итоговую аттестацию. Местная ремонтная компания пригласила его на собеседование. Руководителя интересовали не возраст Дэниела, а его практический опыт и готовность учиться.\n\nПолучив предложение о работе, Дэниел сел на последний поезд домой. На этот раз он возвращался не в тревоге за будущее. Он вёз с собой новое начало.",
        "vocabulary": [("pay the bills","оплачивать счета"),("close a factory","закрыть завод"),("money saved","сбережения"),("on his way home","по дороге домой"),("notice an advertisement","заметить объявление"),("be confident with computers","уверенно пользоваться компьютером"),("give up","сдаться / бросить"),("practical experience","практический опыт"),("willingness to learn","готовность учиться"),("a new beginning","новое начало")],
        "questions": [
            ("Why was Daniel worried when he heard the news?", ["He disliked his colleagues","He had a family and very little savings","He wanted to move abroad"], "He had a family and very little savings", "У него были дети, ипотека и мало сбережений."),
            ("What did he discover at the railway station?", ["A job offer","A free evening course","A message from his manager"], "A free evening course", "Он увидел объявление о бесплатных вечерних курсах."),
            ("Why did Daniel sometimes feel embarrassed?", ["He did not understand the technical words and learned more slowly than younger students","He was always late","He did not like the teacher"], "He did not understand the technical words and learned more slowly than younger students", "Ему было трудно с технической лексикой, а молодые студенты выполняли задания быстрее."),
            ("What interested the repair company manager?", ["Daniel's age","His practical experience and willingness to learn","His previous manager"], "His practical experience and willingness to learn", "Работодатель оценил опыт и желание учиться.")
        ]
    }
})

MOVIES = {
    "The Pursuit of Happyness (2006)": {
        "level":"B1",
        "scene":"Сцены, где Крис пытается убедить работодателей дать ему шанс и проходит сложный отбор.",
        "summary":"Обрати внимание, как герой говорит о своих навыках, сохраняет спокойствие и отвечает на непростые вопросы.",
        "expressions":[("I can handle it.","Я справлюсь."),("I'm willing to learn.","Я готов учиться."),("Give me a chance.","Дайте мне шанс."),("I won't let you down.","Я вас не подведу.")],
        "practice":[("Interviewer","What makes you suitable for this position?","Почему вы подходите на эту должность?"),("Candidate","I'm willing to learn, and I don't give up when things become difficult.","Я готов учиться и не сдаюсь, когда становится трудно."),("Interviewer","Can you give me an example?","Можете привести пример?"),("Candidate","In my previous job, I had to solve problems under pressure.","На предыдущей работе мне приходилось решать проблемы в условиях давления.")],
        "task":"Найди сцену собеседования в оригинальной английской версии. Прослушай её сначала без субтитров, затем с английскими субтитрами. Запиши три фразы, которые смог разобрать."
    },
    "The Intern (2015)": {
        "level":"B1–B2",
        "scene":"Сцены знакомства Бена с новой рабочей командой и разговоры в офисе.",
        "summary":"Следи за вежливыми формулировками, мягкими шутками и тем, как люди общаются на работе.",
        "expressions":[("I thought I'd stop by.","Я подумал, что загляну."),("Let me know if you need anything.","Дайте знать, если что-нибудь понадобится."),("I appreciate that.","Я это ценю."),("That's very kind of you.","Это очень любезно с вашей стороны.")],
        "practice":[("Colleague","Would you like me to show you around?","Хотите, я покажу вам офис?"),("Ben","That would be very kind of you.","Это было бы очень любезно с вашей стороны."),("Colleague","Just let me know if you need anything.","Просто дайте знать, если что-нибудь понадобится."),("Ben","I appreciate that. Thank you.","Я это ценю. Спасибо.")],
        "task":"Найди сцену знакомства Бена с коллегами. Послушай, как актёры произносят короткие вежливые фразы, и повтори их вслух, копируя ритм и интонацию."
    },
    "Forrest Gump (1994)": {
        "level":"A2–B1",
        "scene":"Начальные сцены, где Форрест рассказывает незнакомым людям о себе и своей жизни.",
        "summary":"Слушай простые повествовательные предложения, связки между событиями и американское произношение.",
        "expressions":[("My name is...","Меня зовут..."),("I was born...","Я родился..."),("When I was a child...","Когда я был ребёнком..."),("That's all I have to say about that.","Вот и всё, что я могу об этом сказать.")],
        "practice":[("Listener","Where are you from?","Откуда вы?"),("Forrest","I'm from Alabama.","Я из Алабамы."),("Listener","What was your childhood like?","Каким было ваше детство?"),("Forrest","It was different, but I remember many good things.","Оно было необычным, но я помню много хорошего.")],
        "task":"Найди начало фильма и прослушай короткий фрагмент рассказа Форреста. Сначала попробуй понять общий смысл, затем выпиши знакомые слова и прослушай ещё раз."
    }
}



# Дополнительная библиотека: разнообразные жизненные истории и разговоры.
# Все учебные тексты и диалоги оригинальные; для фильмов используются описания сцен
# и короткие авторские диалоги, а не копии сценариев.

READING["A1"]["История"].update({
    "A Day at the Market": {
        "text": "On Saturday, Anna goes to the market with her mother. They buy apples, bread, eggs and some tomatoes. Anna sees a small dog near the fruit shop. The dog is hungry, so Anna gives it a little water. Then they go home and make lunch together.",
        "translation": "В субботу Анна идёт на рынок с мамой. Они покупают яблоки, хлеб, яйца и немного помидоров. Анна видит маленькую собаку возле фруктовой лавки. Собака голодна, поэтому Анна даёт ей немного воды. Затем они идут домой и вместе готовят обед.",
        "vocabulary": [("on Saturday","в субботу"),("market","рынок"),("buy","покупать"),("near","рядом с"),("hungry","голодный"),("together","вместе")],
        "questions": [("Where does Anna go?",["To the market","To school","To the park"],"To the market","Анна идёт на рынок."),("What does Anna give the dog?",["Some bread","Some water","An apple"],"Some water","Она даёт собаке воды.")]
    },
    "A New Neighbour": {
        "text": "A new family lives next door. Their names are Peter and Lisa. They have a little boy called Max. On Sunday, Peter knocks on our door and says hello. My father invites the family for tea. We talk, laugh and learn about our new neighbours.",
        "translation": "По соседству живёт новая семья. Их зовут Питер и Лиза. У них есть маленький сын по имени Макс. В воскресенье Питер стучит в нашу дверь и здоровается. Мой отец приглашает семью на чай. Мы разговариваем, смеёмся и знакомимся с новыми соседями.",
        "vocabulary": [("next door","по соседству"),("family","семья"),("knock on the door","стучать в дверь"),("invite","приглашать"),("neighbour","сосед"),("learn about","узнавать о")],
        "questions": [("What is the boy's name?",["Ben","Max","Tom"],"Max","Мальчика зовут Макс."),("What does the father invite them for?",["Lunch","Tea","A walk"],"Tea","Отец приглашает их на чай.")]
    },
    "The Lost Bus": {
        "text": "It is Monday morning. Sam is going to work by bus. He is waiting at the bus stop, but the bus is late. He checks the time and calls his manager. He says, 'I'm sorry. The bus is late. I will be there soon.' Ten minutes later, the bus arrives.",
        "translation": "Утро понедельника. Сэм едет на работу на автобусе. Он ждёт на остановке, но автобус опаздывает. Он смотрит на часы и звонит руководителю. Он говорит: «Извините. Автобус опаздывает. Скоро буду». Через десять минут автобус приезжает.",
        "vocabulary": [("bus stop","автобусная остановка"),("late","опаздывающий / поздно"),("check the time","посмотреть на часы"),("call","звонить"),("manager","руководитель"),("soon","скоро")],
        "questions": [("Where is Sam going?",["To work","To the cinema","To the airport"],"To work","Сэм едет на работу."),("Why does he call his manager?",["He is ill","The bus is late","He is lost"],"The bus is late","Автобус опаздывает.")]
    }
})
READING["A1"]["Диалог"].update({
    "At the Doctor's": {
        "dialogue": [("Patient","Good morning. I have a headache.","Доброе утро. У меня болит голова."),("Receptionist","Do you have an appointment?","У вас есть запись?"),("Patient","No. Can I see a doctor today?","Нет. Могу я попасть к врачу сегодня?"),("Receptionist","Yes. Please wait here.","Да. Пожалуйста, подождите здесь."),("Patient","Thank you very much.","Большое спасибо.")],
        "vocabulary": [("headache","головная боль"),("appointment","запись на приём"),("see a doctor","попасть к врачу"),("Please wait here.","Пожалуйста, подождите здесь.")]
    },
    "Asking for Directions": {
        "dialogue": [("Visitor","Excuse me. Where is the railway station?","Извините. Где находится железнодорожный вокзал?"),("Local","Go straight and turn left.","Идите прямо и поверните налево."),("Visitor","Is it far from here?","Это далеко отсюда?"),("Local","No, it's about five minutes on foot.","Нет, примерно пять минут пешком."),("Visitor","Thank you for your help.","Спасибо за помощь.")],
        "vocabulary": [("Excuse me.","Извините."),("railway station","железнодорожный вокзал"),("go straight","идти прямо"),("turn left","повернуть налево"),("on foot","пешком")]
    },
    "Making Plans for Sunday": {
        "dialogue": [("Mia","What are you doing on Sunday?","Что ты делаешь в воскресенье?"),("Alex","I'm free. Why?","Я свободен. Почему?"),("Mia","Would you like to go to the park?","Хочешь пойти в парк?"),("Alex","Yes, that sounds great.","Да, звучит отлично."),("Mia","Let's meet at ten.","Давай встретимся в десять."),("Alex","See you on Sunday!","До встречи в воскресенье!")],
        "vocabulary": [("What are you doing...?","Что ты делаешь...?"),("I'm free.","Я свободен."),("Would you like to...?","Хочешь...?"),("Let's meet...","Давай встретимся...")]
    }
})

READING["A2"]["История"].update({
    "A Weekend in a New City": {
        "text": "Last spring, Elena spent a weekend in Manchester. She booked a small room near the city centre and planned to visit three museums. On Saturday, it rained, so she changed her plans and explored a covered market instead. She tried a local dish and spoke to a friendly shop owner. The weekend was different from what she expected, but she enjoyed every minute.",
        "translation": "Прошлой весной Елена провела выходные в Манчестере. Она забронировала небольшую комнату недалеко от центра и планировала посетить три музея. В субботу пошёл дождь, поэтому она изменила планы и вместо этого исследовала крытый рынок. Она попробовала местное блюдо и поговорила с дружелюбным владельцем магазина. Выходные оказались не такими, как она ожидала, но ей понравилась каждая минута.",
        "vocabulary": [("spend a weekend","провести выходные"),("book a room","забронировать комнату"),("city centre","центр города"),("change plans","изменить планы"),("covered market","крытый рынок"),("expect","ожидать")],
        "questions": [("Why did Elena change her plans?",["The museums were closed","It was raining","She was tired"],"It was raining","В субботу шёл дождь."),("Who did she speak to?",["A hotel manager","A shop owner","A guide"],"A shop owner","Она поговорила с владельцем магазина.")]
    },
    "A Small Act of Kindness": {
        "text": "One evening, Mark noticed an older man standing beside a broken bicycle. The man was trying to repair the chain, but he could not manage it. Mark stopped and offered to help. They worked together for a few minutes and fixed the bicycle. The man thanked him and said that he had been worried about getting home before dark. Mark felt happy because a little help had made someone's evening easier.",
        "translation": "Однажды вечером Марк заметил пожилого мужчину возле сломанного велосипеда. Мужчина пытался починить цепь, но у него не получалось. Марк остановился и предложил помощь. Они вместе поработали несколько минут и починили велосипед. Мужчина поблагодарил его и сказал, что переживал, как добраться домой до наступления темноты. Марк почувствовал радость, потому что небольшая помощь облегчила чей-то вечер.",
        "vocabulary": [("notice","заметить"),("broken bicycle","сломанный велосипед"),("offer to help","предложить помощь"),("manage","справиться"),("get home","добраться домой"),("make something easier","облегчить что-либо")],
        "questions": [("What was wrong with the bicycle?",["A flat tyre","A broken chain","A missing seat"],"A broken chain","У велосипеда слетела или сломалась цепь."),("Why was the man worried?",["He might not get home before dark","He had lost his phone","He was late for work"],"He might not get home before dark","Он переживал, что не успеет домой до темноты.")]
    },
    "Preparing for a Job Interview": {
        "text": "Nadia had an important job interview on Thursday. She read the job description carefully and wrote down examples of her experience. The night before the interview, she prepared her clothes and checked the address. She arrived fifteen minutes early. Although she was nervous, she answered the questions clearly and asked about the team's responsibilities. Two days later, the company invited her to a second interview.",
        "translation": "В четверг у Надии было важное собеседование. Она внимательно прочитала описание вакансии и записала примеры своего опыта. Вечером накануне она подготовила одежду и проверила адрес. Она приехала на пятнадцать минут раньше. Хотя она нервничала, она ясно отвечала на вопросы и спросила об обязанностях команды. Через два дня компания пригласила её на второе собеседование.",
        "vocabulary": [("job interview","собеседование"),("job description","описание вакансии"),("write down","записать"),("the night before","накануне вечером"),("responsibilities","обязанности"),("second interview","второе собеседование")],
        "questions": [("How early did Nadia arrive?",["Five minutes","Fifteen minutes","Half an hour"],"Fifteen minutes","Она приехала на пятнадцать минут раньше."),("What happened two days later?",["She got a holiday","She was invited to a second interview","She changed her job"],"She was invited to a second interview","Её пригласили на второй этап.")]
    }
})
READING["A2"]["Диалог"].update({
    "At the Hotel Reception": {
        "dialogue": [("Guest","Hello. I have a reservation under the name Karimov.","Здравствуйте. У меня бронь на имя Каримов."),("Receptionist","Certainly. Could I see your passport, please?","Конечно. Можно посмотреть ваш паспорт?"),("Guest","Of course. Is breakfast included?","Конечно. Завтрак включён?"),("Receptionist","Yes, it's served from seven until ten.","Да, его подают с семи до десяти."),("Guest","Great. Could you tell me the Wi-Fi password?","Отлично. Не могли бы вы сказать пароль от Wi-Fi?"),("Receptionist","It's written on your key card.","Он написан на вашей ключ-карте.")],
        "vocabulary": [("reservation","бронирование"),("under the name","на имя"),("Could I see...?","Можно посмотреть...?"),("included","включённый"),("be served","подаваться"),("key card","ключ-карта")]
    },
    "Calling About a Job": {
        "dialogue": [("Applicant","Good afternoon. I'm calling about the vacancy you advertised.","Добрый день. Я звоню по поводу опубликованной вами вакансии."),("Manager","Certainly. What would you like to know?","Конечно. Что вы хотели бы узнать?"),("Applicant","Could you tell me about the working hours?","Не могли бы вы рассказать о графике работы?"),("Manager","It's a full-time position, Monday to Friday.","Это работа на полный день, с понедельника по пятницу."),("Applicant","Thank you. How can I send my CV?","Спасибо. Как я могу отправить резюме?"),("Manager","Please email it to our HR department.","Пожалуйста, отправьте его в наш отдел кадров.")],
        "vocabulary": [("vacancy","вакансия"),("advertise","публиковать объявление"),("working hours","рабочий график"),("full-time position","работа на полный день"),("CV","резюме"),("HR department","отдел кадров")]
    },
    "A Problem with a Delivery": {
        "dialogue": [("Customer","Hello. My order hasn't arrived yet.","Здравствуйте. Мой заказ ещё не пришёл."),("Support","I'm sorry to hear that. Could I have your order number?","Мне жаль это слышать. Не могли бы вы назвать номер заказа?"),("Customer","Yes, it's 45821.","Да, 45821."),("Support","Thank you. It looks like the delivery was delayed.","Спасибо. Похоже, доставка задержалась."),("Customer","When can I expect it?","Когда я могу его ожидать?"),("Support","It should arrive tomorrow afternoon.","Он должен прибыть завтра после обеда.")],
        "vocabulary": [("order","заказ"),("hasn't arrived yet","ещё не прибыл"),("order number","номер заказа"),("be delayed","задерживаться"),("expect","ожидать"),("tomorrow afternoon","завтра после обеда")]
    }
})

READING["B1"]["История"].update({
    "Starting Again in a Different Country": {
        "text": "When Amir moved abroad for work, he expected the professional side of his life to be the hardest part. In fact, everyday tasks were more challenging than he had imagined. He had to understand unfamiliar transport rules, arrange documents and communicate with people whose accents were new to him. Instead of avoiding difficult conversations, he began asking colleagues to explain expressions he did not understand. After several months, he felt more independent and started helping new arrivals.",
        "translation": "Когда Амир переехал за границу ради работы, он ожидал, что самой сложной частью будет профессиональная деятельность. На самом деле повседневные задачи оказались труднее, чем он представлял. Ему пришлось разобраться в незнакомых правилах транспорта, оформить документы и общаться с людьми с непривычными для него акцентами. Вместо того чтобы избегать сложных разговоров, он начал просить коллег объяснять незнакомые выражения. Через несколько месяцев он почувствовал себя самостоятельнее и стал помогать новым приезжим.",
        "vocabulary": [("move abroad","переехать за границу"),("everyday tasks","повседневные задачи"),("unfamiliar","незнакомый"),("arrange documents","оформить документы"),("avoid","избегать"),("new arrivals","новые приезжие")],
        "questions": [("What did Amir find most challenging?",["His technical duties","Everyday tasks","Finding a hobby"],"Everyday tasks","Повседневные дела оказались сложнее профессиональной работы."),("How did he improve his communication?",["He avoided conversations","He asked colleagues to explain expressions","He stopped meeting people"],"He asked colleagues to explain expressions","Он просил коллег объяснять незнакомые выражения.")]
    },
    "The Cost of a Shortcut": {
        "text": "A small business owner decided to save money by choosing the cheapest delivery company. At first, the decision seemed sensible. However, several orders arrived late, and two customers received damaged products. The owner realised that the low price had hidden costs: complaints, refunds and lost trust. After comparing different providers, she chose a more reliable service. It was more expensive, but customer satisfaction improved and repeat orders increased.",
        "translation": "Владелец небольшого бизнеса решил сэкономить, выбрав самую дешёвую службу доставки. Сначала решение казалось разумным. Однако несколько заказов прибыли с опозданием, а два клиента получили повреждённые товары. Владелица поняла, что низкая цена скрывала дополнительные издержки: жалобы, возвраты денег и потерю доверия. Сравнив разных поставщиков услуг, она выбрала более надёжную службу. Это стоило дороже, но удовлетворённость клиентов выросла, как и число повторных заказов.",
        "vocabulary": [("seem sensible","казаться разумным"),("hidden costs","скрытые издержки"),("damaged products","повреждённые товары"),("refund","возврат денег"),("reliable","надёжный"),("repeat orders","повторные заказы")],
        "questions": [("What was the result of choosing the cheapest service?",["Faster delivery","Late and damaged orders","More customers"],"Late and damaged orders","Некоторые заказы опоздали или были повреждены."),("Why did the owner change providers?",["To improve reliability and trust","To reduce the number of orders","To close the business"],"To improve reliability and trust","Она хотела восстановить качество обслуживания и доверие.")]
    },
    "A Family Conversation": {
        "text": "For months, Sara had been considering a course that could help her change careers. The course required evening study and a significant financial commitment. Her family supported the idea but worried that she was already exhausted. During an honest conversation, they agreed to share some household responsibilities and review the budget together. The decision did not remove every difficulty, but it turned a personal ambition into a realistic family plan.",
        "translation": "Несколько месяцев Сара обдумывала обучение, которое могло помочь ей сменить профессию. Курс требовал вечерних занятий и значительных финансовых вложений. Семья поддерживала эту идею, но беспокоилась, что Сара и так сильно устаёт. Во время откровенного разговора они договорились разделить часть домашних обязанностей и вместе пересмотреть бюджет. Решение не устранило все трудности, но превратило личную мечту в реалистичный семейный план.",
        "vocabulary": [("consider a course","обдумывать обучение"),("change careers","сменить профессию"),("financial commitment","финансовые обязательства"),("exhausted","измотанный"),("household responsibilities","домашние обязанности"),("ambition","стремление / амбиция")],
        "questions": [("What worried Sara's family?",["The course location","Her level of English","That she was already exhausted"],"That she was already exhausted","Семья переживала из-за её усталости."),("What did they agree to do?",["Share responsibilities and review the budget","Move to another city","Cancel the course"],"Share responsibilities and review the budget","Они решили разделить обязанности и проверить бюджет.")]
    }
})
READING["B1"]["Диалог"].update({
    "A Flat Viewing": {
        "dialogue": [("Tenant","Thanks for showing me the flat. Could I ask a few questions?","Спасибо, что показали квартиру. Можно задать несколько вопросов?"),("Agent","Of course. What would you like to know?","Конечно. Что вы хотели бы узнать?"),("Tenant","Are heating and water included in the rent?","Отопление и вода включены в аренду?"),("Agent","Water is included, but heating is paid separately.","Вода включена, но отопление оплачивается отдельно."),("Tenant","And how long is the minimum rental period?","А какой минимальный срок аренды?"),("Agent","The contract is for twelve months, with a break clause after six.","Договор на двенадцать месяцев, с возможностью расторжения после шести.")],
        "vocabulary": [("show someone around","показать кому-либо помещение"),("included in the rent","включено в аренду"),("paid separately","оплачивается отдельно"),("rental period","срок аренды"),("break clause","условие досрочного расторжения")]
    },
    "Giving Feedback Politely": {
        "dialogue": [("Manager","How do you think the presentation went?","Как ты думаешь, как прошла презентация?"),("Colleague","The main points were clear, and the examples were useful.","Основные тезисы были понятны, а примеры полезны."),("Manager","Was there anything we could improve?","Есть что-нибудь, что мы могли бы улучшить?"),("Colleague","Perhaps we could reduce the amount of text on the slides.","Возможно, можно сократить количество текста на слайдах."),("Manager","That's helpful feedback. I'll keep that in mind.","Это полезное замечание. Я учту его."),("Colleague","I'm happy to review the next version if you like.","Я с удовольствием посмотрю следующую версию, если хотите.")],
        "vocabulary": [("main points","основные тезисы"),("go well","пройти хорошо"),("reduce the amount","сократить количество"),("feedback","обратная связь"),("keep that in mind","принять это к сведению"),("review a version","проверить версию")]
    },
    "At the Airport": {
        "dialogue": [("Passenger","Excuse me, my connecting flight has been cancelled.","Извините, мой стыковочный рейс отменили."),("Staff","I'm sorry about that. May I see your boarding pass?","Сожалею. Можно посмотреть ваш посадочный талон?"),("Passenger","Here it is. I need to reach Berlin tonight.","Вот он. Мне нужно попасть в Берлин сегодня вечером."),("Staff","There is another flight at eight thirty. I can check availability.","Есть другой рейс в восемь тридцать. Я могу проверить наличие мест."),("Passenger","Would I need to collect my luggage?","Мне нужно будет получить багаж?"),("Staff","No, it should be transferred automatically.","Нет, его должны перевезти автоматически.")],
        "vocabulary": [("connecting flight","стыковочный рейс"),("cancelled","отменённый"),("boarding pass","посадочный талон"),("availability","наличие мест"),("collect luggage","получить багаж"),("transferred automatically","перевезён автоматически")]
    }
})

READING["B2"]["История"].update({
    "When Success Changes Your Priorities": {
        "text": "After years of building her career, Leila finally reached the position she had once considered the ultimate goal. The promotion brought greater influence and financial security, but it also demanded longer hours and constant availability. At first, she treated exhaustion as a temporary price of success. Eventually, she recognised that the arrangement was affecting her relationships and health. She negotiated clearer boundaries with her employer and began mentoring younger colleagues. Her definition of achievement changed: progress mattered, but so did having a life beyond work.",
        "translation": "После многих лет построения карьеры Лейла наконец достигла должности, которую когда-то считала главной целью. Повышение принесло больше влияния и финансовую стабильность, но потребовало более долгих рабочих часов и постоянной доступности. Сначала она считала усталость временной платой за успех. Со временем она поняла, что такой режим влияет на отношения и здоровье. Она договорилась с работодателем о более чётких границах и начала наставлять молодых коллег. Её представление о достижениях изменилось: развитие важно, но важна и жизнь за пределами работы.",
        "vocabulary": [("ultimate goal","конечная цель"),("financial security","финансовая стабильность"),("constant availability","постоянная доступность"),("temporary price","временная цена"),("clearer boundaries","более чёткие границы"),("mentor","быть наставником"),("achievement","достижение")],
        "questions": [("What was the unexpected cost of the promotion?",["Less responsibility","Longer hours and constant availability","Lower salary"],"Longer hours and constant availability","Повышение потребовало больше времени и постоянной доступности."),("How did Leila redefine achievement?",["Only as a higher salary","As career progress balanced with life outside work","As avoiding responsibility"],"As career progress balanced with life outside work","Она стала ценить баланс между карьерой и личной жизнью.")]
    },
    "A Community That Solved Its Own Problem": {
        "text": "Residents of a neighbourhood had complained for years about an unsafe, neglected public space. Official plans were repeatedly delayed, so a group of volunteers decided to take action. They organised meetings, collected evidence and approached local businesses for support. The first improvements were modest: better lighting, clean pathways and a shared garden. Yet the project did more than improve the area. It created relationships between people who had previously lived side by side without speaking. The experience demonstrated how local initiative can complement public services, even when it cannot replace them.",
        "translation": "Жители района годами жаловались на небезопасное и заброшенное общественное пространство. Официальные планы неоднократно откладывались, поэтому группа добровольцев решила действовать самостоятельно. Они организовали встречи, собрали факты и обратились за поддержкой к местным предприятиям. Первые улучшения были скромными: освещение, чистые дорожки и общий сад. Но проект не только улучшил территорию. Он создал связи между людьми, которые раньше жили рядом, почти не разговаривая. Этот опыт показал, как местная инициатива может дополнять общественные службы, хотя и не заменяет их.",
        "vocabulary": [("neglected","заброшенный"),("repeatedly delayed","неоднократно откладывался"),("take action","действовать"),("collect evidence","собирать факты"),("modest improvements","скромные улучшения"),("local initiative","местная инициатива"),("complement","дополнять")],
        "questions": [("Why did volunteers organise the project?",["Official plans kept being delayed","The area was already perfect","Businesses ordered them to"],"Official plans kept being delayed","Официальные планы постоянно откладывались."),("What was one wider benefit?",["Higher house prices","Stronger relationships among neighbours","Fewer public services"],"Stronger relationships among neighbours","Люди стали общаться и сотрудничать.")]
    },
    "The Courage to Admit a Mistake": {
        "text": "During a major project, a team leader realised that an early decision had been based on incomplete information. Concealing the mistake might have protected her reputation in the short term, but it would have exposed the organisation to greater risks. She informed the team, explained what had gone wrong and proposed a revised plan. Although the news was uncomfortable, colleagues appreciated her honesty. The project was delayed, yet the team recovered trust and developed a stronger process for checking important assumptions.",
        "translation": "Во время крупного проекта руководитель команды поняла, что одно из ранних решений было основано на неполной информации. Сокрытие ошибки могло бы ненадолго защитить её репутацию, но подвергло бы организацию большему риску. Она сообщила команде, объяснила, что пошло не так, и предложила пересмотренный план. Хотя новость была неприятной, коллеги оценили её честность. Проект задержался, но команда восстановила доверие и разработала более надёжный процесс проверки важных предположений.",
        "vocabulary": [("incomplete information","неполная информация"),("conceal a mistake","скрыть ошибку"),("in the short term","в краткосрочной перспективе"),("expose to risk","подвергать риску"),("revised plan","пересмотренный план"),("recover trust","восстановить доверие"),("assumption","предположение")],
        "questions": [("Why did the leader admit the mistake?",["To avoid greater risks","To finish earlier","To blame a colleague"],"To avoid greater risks","Сокрытие ошибки могло подвергнуть организацию большему риску."),("What improved after the incident?",["The project deadline","The team's checking process and trust","The project budget"],"The team's checking process and trust","Команда восстановила доверие и улучшила проверку предположений.")]
    }
})
READING["B2"]["Диалог"].update({
    "Negotiating a Flexible Schedule": {
        "dialogue": [("Employee","I'd like to discuss whether a more flexible schedule might be possible.","Я хотел бы обсудить, возможен ли более гибкий график."),("Director","What arrangement did you have in mind?","Какой вариант вы предлагаете?"),("Employee","I could start earlier and work from home two days a week, while remaining available for team meetings.","Я мог бы начинать раньше и работать из дома два дня в неделю, оставаясь доступным для командных встреч."),("Director","My main concern is maintaining communication across the team.","Моё главное опасение — сохранить взаимодействие внутри команды."),("Employee","That is understandable. We could agree on core hours and review the arrangement after a month.","Это понятно. Мы могли бы согласовать основные часы присутствия и пересмотреть договорённость через месяц."),("Director","A trial period sounds reasonable. Let's put the details in writing.","Пробный период звучит разумно. Давайте зафиксируем детали письменно.")],
        "vocabulary": [("flexible schedule","гибкий график"),("arrangement","договорённость / вариант"),("remain available","оставаться доступным"),("main concern","главное опасение"),("core hours","основные часы работы"),("trial period","пробный период"),("put in writing","зафиксировать письменно")]
    },
    "Disagreeing Without Conflict": {
        "dialogue": [("Alex","I understand the argument for launching immediately, but I'm concerned that the testing period has been too short.","Я понимаю аргументы в пользу немедленного запуска, но меня беспокоит, что период тестирования был слишком коротким."),("Priya","That's a valid concern. What would you consider sufficient?","Это обоснованное опасение. Что вы считаете достаточным?"),("Alex","An additional week would allow us to examine the feedback and address the most serious issues.","Ещё одна неделя позволила бы изучить отзывы и устранить самые серьёзные проблемы."),("Priya","Would that affect the launch date significantly?","Это существенно повлияет на дату запуска?"),("Alex","Possibly, but a short delay may prevent a much more costly problem later.","Возможно, но небольшая задержка может предотвратить гораздо более серьёзную проблему в будущем."),("Priya","I see your point. Let's compare the risks before deciding.","Понимаю вашу мысль. Давайте сравним риски, прежде чем принимать решение.")],
        "vocabulary": [("launch immediately","запустить немедленно"),("testing period","период тестирования"),("valid concern","обоснованное опасение"),("address an issue","устранить проблему"),("significantly","существенно"),("costly problem","дорогостоящая проблема"),("I see your point.","Я понимаю вашу мысль.")]
    },
    "Discussing a Long-Term Plan": {
        "dialogue": [("Consultant","The current figures suggest that demand is growing, although the trend may not continue at the same rate.","Текущие показатели говорят о росте спроса, хотя эта тенденция может не сохраниться с той же скоростью."),("Owner","So would you recommend expanding now?","То есть вы рекомендуете расширяться сейчас?"),("Consultant","Not immediately. I'd first strengthen the existing operation and build a financial reserve.","Не сразу. Сначала я бы укрепил текущую деятельность и создал финансовый резерв."),("Owner","Would that mean postponing the second location?","Это означает отложить открытие второй точки?"),("Consultant","For the time being, yes. It would give you room to respond if conditions change.","Пока да. Это даст вам возможность реагировать, если условия изменятся."),("Owner","That seems cautious, but sensible. Let's set measurable targets for the next quarter.","Это кажется осторожным, но разумным. Давайте установим измеримые цели на следующий квартал.")],
        "vocabulary": [("current figures","текущие показатели"),("at the same rate","с той же скоростью"),("strengthen the operation","укрепить деятельность"),("financial reserve","финансовый резерв"),("for the time being","пока что"),("measurable targets","измеримые цели"),("next quarter","следующий квартал")]
    }
})

MOVIES.update({
    "Paddington (2014)": {
        "level":"A1–A2",
        "scene":"Начальные сцены знакомства Паддингтона с семьёй Браун и его первые просьбы о помощи в Лондоне.",
        "summary":"Подходит для тренировки простых вопросов, приветствий, просьб и британского произношения. Обрати внимание на вежливые формулировки.",
        "expressions":[("Could you help me, please?","Не могли бы вы мне помочь?"),("I'm looking for...","Я ищу..."),("It's very kind of you.","Это очень любезно с вашей стороны."),("Where can I find...?","Где я могу найти...?")],
        "practice":[("Visitor","Excuse me. I'm new here. Could you help me?","Извините. Я здесь впервые. Не могли бы вы мне помочь?"),("Local","Of course. What are you looking for?","Конечно. Что вы ищете?"),("Visitor","I'm looking for the train station.","Я ищу железнодорожный вокзал."),("Local","It's near the big bridge. I can show you.","Он возле большого моста. Я могу вам показать.")],
        "task":"Найди сцену, где Паддингтон впервые знакомится с людьми в Лондоне. Послушай приветствия и простые просьбы. Выпиши три вежливые фразы."
    },
    "Home Alone (1990)": {
        "level":"A2",
        "scene":"Сцены, где Кевин остаётся один дома и пытается самостоятельно организовать свой день.",
        "summary":"Повседневная американская речь, домашние дела, покупки и выражение эмоций. Слушай короткие фразы и повелительные конструкции.",
        "expressions":[("I can do it myself.","Я могу сделать это сам."),("What's going on?","Что происходит?"),("I need to get...","Мне нужно достать / купить..."),("Be careful!","Будь осторожен!")],
        "practice":[("Friend","Are you going to the shop?","Ты собираешься в магазин?"),("Kevin","Yes. I need to get some milk and bread.","Да. Мне нужно купить молоко и хлеб."),("Friend","Do you need any help?","Тебе нужна помощь?"),("Kevin","No, thanks. I can do it myself.","Нет, спасибо. Я справлюсь сам.")],
        "task":"Найди сцену, где Кевин занимается домашними делами или покупками. Отметь знакомые слова о доме и покупках."
    },
    "The King's Speech (2010)": {
        "level":"B1–B2",
        "scene":"Сцены занятий короля с логопедом Лайонелом и разговоров о страхе публичных выступлений.",
        "summary":"Полезно для британского произношения, формальной речи, выражения сомнений и постепенного преодоления трудностей.",
        "expressions":[("I find it difficult to...","Мне трудно..."),("Take your time.","Не торопитесь."),("I need to be able to...","Мне необходимо уметь..."),("Let's try again.","Давайте попробуем ещё раз.")],
        "practice":[("Coach","What do you find most difficult about speaking in public?","Что вам труднее всего даётся в публичных выступлениях?"),("Speaker","I become tense, and I start thinking about every word.","Я напрягаюсь и начинаю думать над каждым словом."),("Coach","Let's focus on communicating rather than being perfect.","Давайте сосредоточимся на общении, а не на совершенстве."),("Speaker","I suppose I need to give myself time to improve.","Пожалуй, мне нужно дать себе время, чтобы улучшить навыки.")],
        "task":"Найди одну из тренировочных сцен. Слушай паузы, ударение и интонацию. Повтори короткие фразы, не стараясь копировать длинные реплики дословно."
    },
    "The Devil Wears Prada (2006)": {
        "level":"B1–B2",
        "scene":"Сцены собеседования Энди и её первых рабочих дней в редакции журнала.",
        "summary":"Тренировка офисной лексики, быстрых инструкций, профессионального общения и понимания речи в быстром темпе.",
        "expressions":[("I'll take care of it.","Я этим займусь."),("What would you like me to do?","Что вы хотели бы, чтобы я сделал(а)?"),("I'm working on it.","Я над этим работаю."),("Could you clarify that?","Не могли бы вы это уточнить?")],
        "practice":[("Editor","I need the updated schedule before the meeting.","Мне нужен обновлённый график до встречи."),("Assistant","I'm working on it. Would you like the printed version as well?","Я над этим работаю. Вам также нужна распечатанная версия?"),("Editor","Yes, and please check the figures once more.","Да, и, пожалуйста, ещё раз проверьте цифры."),("Assistant","Certainly. I'll send everything before noon.","Конечно. Я всё отправлю до полудня.")],
        "task":"Найди сцену собеседования или один из первых рабочих эпизодов. Попробуй уловить, как быстро произносятся короткие рабочие поручения."
    },
    "The Terminal (2004)": {
        "level":"A2–B1",
        "scene":"Сцены, где Виктор пытается объясниться с сотрудниками аэропорта и разобраться в новых правилах.",
        "summary":"Хорошая практика для вопросов, объяснения проблемы, просьб повторить сказанное и общения с незнакомыми людьми.",
        "expressions":[("I don't understand.","Я не понимаю."),("Could you repeat that?","Не могли бы вы повторить?"),("What does this mean?","Что это означает?"),("I need some information.","Мне нужна информация.")],
        "practice":[("Traveller","I'm sorry, I don't understand the form.","Извините, я не понимаю эту форму."),("Officer","Which part is difficult?","Какая часть вызывает трудности?"),("Traveller","Could you explain this question, please?","Не могли бы вы объяснить этот вопрос?"),("Officer","Certainly. It asks where you are staying.","Конечно. Здесь спрашивают, где вы остановитесь.")],
        "task":"Найди эпизод общения Виктора с сотрудниками аэропорта. Слушай, как он просит объяснить правила и реагирует на незнакомые слова."
    },
    "Erin Brockovich (2000)": {
        "level":"B2",
        "scene":"Сцены, где Эрин разговаривает с жителями и собирает сведения для расследования.",
        "summary":"Более сложная разговорная речь, уточняющие вопросы, настойчивость и умение добиваться конкретных ответов.",
        "expressions":[("Let me get this straight.","Давайте я правильно уточню."),("What exactly happened?","Что именно произошло?"),("I need to understand the full picture.","Мне нужно понять всю картину."),("Could you walk me through it?","Не могли бы вы подробно объяснить, как всё происходило?")],
        "practice":[("Researcher","Could you walk me through what happened?","Не могли бы вы подробно рассказать, что произошло?"),("Resident","It started several years ago, but nobody explained the reason.","Это началось несколько лет назад, но никто не объяснил причину."),("Researcher","Let me get this straight. You reported the problem more than once?","Давайте уточню. Вы сообщали о проблеме больше одного раза?"),("Resident","Yes, and we never received a clear answer.","Да, и мы так и не получили ясного ответа.")],
        "task":"Найди сцену разговора Эрин с местными жителями. Обрати внимание на уточняющие вопросы, связную речь и разговорные сокращения."
    },
    "The Martian (2015)": {
        "level":"B2",
        "scene":"Сцены, где Марк Уотни объясняет свои решения и команда обсуждает способы его спасения.",
        "summary":"Научная и рабочая лексика, объяснение причин и следствий, обсуждение вариантов и аргументация.",
        "expressions":[("Here's what we know.","Вот что нам известно."),("The main problem is...","Главная проблема заключается в..."),("We need to figure out how to...","Нам нужно разобраться, как..."),("That leaves us with...","В результате у нас остаётся...")],
        "practice":[("Engineer","The main problem is the limited power supply.","Главная проблема — ограниченный источник энергии."),("Scientist","Then we need to figure out how to reduce consumption.","Тогда нам нужно разобраться, как сократить потребление."),("Engineer","That may affect the schedule, but it gives us another option.","Это может повлиять на график, но даст нам ещё один вариант."),("Scientist","Let's compare the risks before we make a decision.","Давайте сравним риски, прежде чем принимать решение.")],
        "task":"Найди сцену, где команда обсуждает план спасения. Выпиши фразы, которыми герои объясняют проблему, предлагают решение и оценивают риски."
    }
})


def render_reading_listening(speak):
    st.subheader("📖 Reading & Listening")
    st.caption("Читай, слушай, пополняй словарь и постепенно переходи от A1 к B2.")
    tab_read, tab_movies = st.tabs(["📚 Рассказы и диалоги", "🎬 English Through Movies"])
    with tab_read:
        level = st.selectbox("Уровень", ["A1", "A2", "B1", "B2"], key="reading_level")
        kind = st.radio("Тип материала", ["История", "Диалог"], horizontal=True, key="reading_kind")
        lessons = READING[level][kind]
        title = st.selectbox("Выбери материал", list(lessons), key=f"reading_title_{level}_{kind}")
        lesson = lessons[title]
        st.markdown(f"### {title}")
        st.caption(f"Уровень {level} · {kind}")
        if kind == "История":
            st.markdown("#### Прочитай на английском")
            st.write(lesson["text"])
            speak(lesson["text"], f"reading_{level}_{title}")
            with st.expander("🇷🇺 Показать перевод"):
                st.write(lesson["translation"])
        else:
            st.markdown("#### Прослушай диалог и прочитай реплики")
            for i, (speaker, en, ru) in enumerate(lesson["dialogue"]):
                left, right = st.columns([5, 1])
                with left:
                    st.markdown(f"**{speaker}:** {en}")
                    st.caption(ru)
                with right:
                    speak(en, f"reading_dialogue_{level}_{title}_{i}", "🔊")
        st.markdown("#### 🧠 Новые слова и выражения")
        for i, (en, ru) in enumerate(lesson["vocabulary"]):
            c1, c2 = st.columns([3, 1])
            c1.write(f"**{en}** — {ru}")
            speak(en, f"reading_vocab_{level}_{title}_{i}", "🔊 Слушать")
        if "questions" in lesson:
            st.markdown("#### Проверь понимание")
            for i, (question, options, correct, explanation) in enumerate(lesson["questions"]):
                answer = st.radio(question, options, key=f"reading_q_{level}_{title}_{i}")
                if st.button("Проверить", key=f"reading_check_{level}_{title}_{i}"):
                    if answer == correct:
                        st.success("Правильно!")
                    else:
                        st.error("Пока неверно. Правильный ответ: " + correct)
                    st.caption(explanation)
        else:
            st.markdown("#### Проверь понимание")
            st.write("1. Кто участвует в разговоре?  2. Какую полезную фразу ты можешь использовать в жизни?")
            st.text_area("Напиши короткий ответ на английском", key=f"reading_open_{level}_{title}", height=90)
        st.info("Совет: сначала прочитай без перевода, затем прослушай английский текст и только после этого открой русский перевод.")
    with tab_movies:
        st.markdown("### Учимся понимать живую английскую речь")
        st.write("Здесь не копируется сценарий фильма. Мы разбираем ситуацию, полезные выражения и создаём собственный учебный диалог по её мотивам.")
        movie = st.selectbox("Выбери фильм", list(MOVIES), key="movie_english_choice")
        item = MOVIES[movie]
        st.caption(f"Рекомендуемый уровень: {item['level']}")
        st.markdown("**Какую сцену найти:** " + item["scene"])
        st.write(item["summary"])
        st.markdown("#### Полезные выражения")
        for i, (en, ru) in enumerate(item["expressions"]):
            st.write(f"**{en}** — {ru}")
            speak(en, f"movie_expression_{movie}_{i}", "🔊 Прослушать")
        st.markdown("#### Авторский учебный диалог по мотивам ситуации")
        for i, (speaker, en, ru) in enumerate(item["practice"]):
            st.markdown(f"**{speaker}:** {en}")
            st.caption(ru)
            speak(en, f"movie_practice_{movie}_{i}", "🔊")
        st.markdown("#### Твоё задание")
        st.write(item["task"])
        st.caption("Таймкоды не указываем: они различаются в разных версиях фильма. Ищи сцену по описанию.")
