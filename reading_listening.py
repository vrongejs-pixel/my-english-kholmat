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
