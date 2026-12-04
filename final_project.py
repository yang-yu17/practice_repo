import random

# Quit: can quit at any input
def game_input(prompt):
    answer = input(prompt).strip()
    if answer.upper() in ["Q", "QUIT"]:
        print("\nThank you for playing!")
        print("Goodbye!")
        raise SystemExit(0)
    return answer

# level 1: Abbreviations Dictionary
abbreviations = {'LOL': {'meaning': 'Laugh out loud',
         'wrong': ['Look over letters', 'Leave on lunch', 'Laugh or leave']},
 'BRB': {'meaning': 'Be right back',
         'wrong': ['Better run back', 'Bring red bags', 'Be ready before']},
 'IDK': {'meaning': "I don't know", 'wrong': ['I do know', "I don't knock", 'I dislike ketchup']},
 'BTW': {'meaning': 'By the way',
         'wrong': ['Behind the wall', 'Bring the water', 'Before the weekend']},
 'TBH': {'meaning': 'To be honest', 'wrong': ['To be helpful', 'To be heard', 'Try being humble']},
 'FR': {'meaning': 'For real', 'wrong': ['Final reminder', 'Feeling relaxed', 'Friendly reply']},
 'NGL': {'meaning': 'Not gonna lie',
         'wrong': ['Never gonna leave', 'Not getting lost', 'No good luck']},
 'IIRC': {'meaning': 'If I recall correctly',
          'wrong': ['If I respond calmly',
                    'I immediately regret commenting',
                    'I imagine random consequences']},
 'AFAIK': {'meaning': 'As far as I know',
           'wrong': ['As fast as I know',
                     'As funny as I knew',
                     'Always find answers in knowledge']},
 'FWIW': {'meaning': "For what it's worth",
          'wrong': ['Forget what I wrote', 'Find what I want', 'For whoever is watching']},
 'ICYMI': {'meaning': 'In case you missed it',
           'wrong': ['I can yield my ideas', "I can't yet make it", 'In class you mentioned it']},
 'IYKYK': {'meaning': 'If you know, you know',
           'wrong': ['If you keep your keys',
                     'If you kick your kite',
                     'If you know your keywords']},
 'ISTG': {'meaning': 'I swear to God',
          'wrong': ['I started the game', 'I sent the gift', 'I saw that group']},
 'WDYM': {'meaning': 'What do you mean',
          'wrong': ['When did you move', "Why don't you message", 'Where did you meet']},
 'SMH': {'meaning': 'Shaking my head',
         'wrong': ['Save my homework', 'Show me how', 'Send more hints']}}

# level 2: Slang Dictionary
slang = {
    "slay": "Do something extremely well",
    "ate": "Did an amazing job",
    "no cap": "I'm being serious",
    "sus": "Suspicious",
    "ghosted": "Suddenly stopped communicating",
    "spill the tea": "Share gossip",
    "I'm cooked": "I'm in trouble",
    "lowkey": "Secretly or somewhat",
    "bet": "Okay or agreed",
    "GOAT": "Greatest of all time"
}


# level 2: Emoji Dictionary
emojis = {
    "😂": "Laughing",
    "💀": "Dying of laughter",
    "🔥": "Amazing or excellent",
    "😭": "Crying or strong emotion",
    "❤️": "Love or affection",
    "👀": "Curiosity or interest",
    "😱": "Shock or surprise",
    "🙄": "Annoyance",
    "👏": "Applause or approval",
    "😍": "Admiration"
}

# level 3: Context Dictionary Combinate messages,slang, emojis, and meanings.
contexts = {'humor': {'messages': ['That joke was hilarious.',
                        'That video was so funny.',
                        "I can't stop laughing."],
           'slang': {'LOL': 'Laugh out loud', 'LMAO': 'Laughing very hard'},
           'emojis': {'😂': 'Expresses laughter', '💀': 'Means dying of laughter'},
           'meaning': 'The person finds something extremely funny.',
           'wrong': ['The speaker is embarrassed by their own mistake.',
                     'The speaker is shocked by unexpected news.',
                     'The speaker is laughing politely to hide annoyance.']},
 'compliment': {'messages': ['Your outfit looks amazing.',
                             'Your performance was incredible.',
                             'You did such a great job.'],
                'slang': {'You ate': 'You did an amazing job',
                          'You slayed': 'You did extremely well'},
                'emojis': {'🔥': 'Expresses praise', '😍': 'Expresses admiration'},
                'meaning': 'The person is giving someone a compliment.',
                'wrong': ['The speaker is asking for advice about their own appearance.',
                          'The speaker is praising their own achievement.',
                          'The speaker is criticizing the other person sarcastically.']},
 'trouble': {'messages': ['I forgot to submit my homework.',
                          'I failed my exam.',
                          'I missed an important deadline.'],
             'slang': {"I'm cooked": "I'm in trouble", "I'm done": "I'm overwhelmed"},
             'emojis': {'💀': 'Expresses trouble or despair',
                        '😭': 'Expresses sadness or frustration'},
             'meaning': 'The person is upset or in trouble.',
             'wrong': ['The speaker is relieved that a problem has been solved.',
                       'The speaker is joking about someone else’s mistake.',
                       'The speaker is annoyed by someone else’s behavior.']},
 'surprise': {'messages': ['I just won a free trip.',
                           'My favorite singer is coming here.',
                           "I can't believe this happened."],
              'slang': {'OMG': 'Oh my God', 'No way': "I can't believe it"},
              'emojis': {'😱': 'Expresses shock', '😳': 'Expresses surprise'},
              'meaning': 'The person is surprised or shocked.',
              'wrong': ['The speaker expected this news all along.',
                        'The speaker doubts that the news is true.',
                        'The speaker is thanking someone for a favor.']},
 'annoyance': {'messages': ['My friend canceled our plans again.',
                            'The bus is late again.',
                            'Someone cut in front of me.'],
               'slang': {'SMH': 'Shaking my head', 'Bruh': 'Expresses disbelief or frustration'},
               'emojis': {'🙄': 'Expresses annoyance', '😒': 'Expresses dissatisfaction'},
               'meaning': 'The person is annoyed or frustrated.',
               'wrong': ['The speaker is worried about their own mistake.',
                         'The speaker is amused by the repeated situation.',
                         'The speaker is relieved the situation is over.']},
 'gratitude': {'messages': ['You covered my shift.',
                            'You sent me the notes.',
                            'You helped me move.'],
               'slang': {'TYSM': 'Thank you so much',
                         'You’re a real one': 'You are a reliable friend'},
               'emojis': {'🙏': 'Gratitude', '❤️': 'Warm appreciation'},
               'meaning': 'The speaker is thanking someone for their help.',
               'wrong': ['The speaker is asking someone for another favor.',
                         'The speaker is apologizing for not helping.',
                         'The speaker is congratulating someone on a personal achievement.']}}

# multiple choice
def generate_options(correct, meanings):
    wrong_answers = []
    # incorrect answers
    for meaning in meanings:
        if meaning != correct:
            wrong_answers.append(meaning)

    # Randomly select three incorrect answers
    options = random.sample(wrong_answers, 3)
    # Add the correct answer
    options.append(correct)
    # Shuffle the answer choices
    random.shuffle(options)
    return options

# display
def ask_question(question, correct, options, explanation):
    print("\n" + "-" * 50)
    print(question)
    print("A.", options[0])
    print("B.", options[1])
    print("C.", options[2])
    print("D.", options[3])

    # Get answer
    answer = game_input("Your answer (A/B/C/D or Q to quit): ").strip().upper()

    # Check the input is valid
    while answer not in ["A", "B", "C", "D"]:
        answer = game_input("Please enter A, B, C, D, or Q: ").strip().upper()

    # Convert answer to an index
    if answer == "A":
        index = 0
    elif answer == "B":
        index = 1
    elif answer == "C":
        index = 2
    else:
        index = 3

    # Check the answer
    if options[index] == correct:
        print("\nCorrect! +10 points")
        score = 10
    else:
        print("\nIncorrect!")
        score = 0

    print("Correct answer:", correct)
    print("Explanation:", explanation)

    return score

# level 1
def level1():
    print("\n" + "=" * 50)
    print("LEVEL 1: ABBREVIATIONS")
    print("Guess the meaning of each abbreviation.")
    print("=" * 50)
    score = 0

    # Randomly select five different abbreviations.
    words = random.sample(list(abbreviations.keys()), 5)
    for i in range(5):
        print("\nQuestion", i + 1, "/ 5")
        # Randomly select an abbreviation.
        word = words[i]
        # Find the correct meaning.
        correct = abbreviations[word]["meaning"]
        # Copy the three incorrect answers for this abbreviation.
        options = abbreviations[word]["wrong"].copy()
        # Add the correct answer and shuffle the options.
        options.append(correct)
        random.shuffle(options)

        question = "What does " + word + " commonly stand for in online chats?"
        explanation = word + " stands for " + correct + "."

        # Ask the question and update the score.
        score += ask_question(
            question,
            correct,
            options,
            explanation
        )
        print("Current Level Score:", score)
    print("\nLevel 1 Score:", score, "/ 50")
    return score

# level 2
def level2():
    print("\n" + "=" * 50)
    print("LEVEL 2: SLANG AND EMOJI")
    print("Guess the common online meaning.")
    print("=" * 50)
    score = 0
    slang_words = list(slang.keys())
    emoji_words = list(emojis.keys())
    # Generate five questions.
    for i in range(5):
        print("\nQuestion", i + 1, "/ 5")
        # Randomly choose a question type.
        question_type = random.choice(["slang", "emoji"])
        # Slang question.
        if question_type == "slang":
            word = random.choice(slang_words)
            slang_words.remove(word)
            correct = slang[word]
            options = generate_options(
                correct,
                list(slang.values())
            )
            question = (
                "What does the slang '" + word +
                "' commonly mean online?"
            )
            explanation = (
                word + " can mean " + correct +
                " in informal communication."
            )
        # Emoji question.
        else:
            word = random.choice(emoji_words)
            emoji_words.remove(word)
            correct = emojis[word]
            options = generate_options(
                correct,
                list(emojis.values())
            )
            question = (
                "What is a common online meaning of " +
                word + "?"
            )
            explanation = (
                word + " can express " + correct +
                ". Its meaning may depend on context."
            )

        # Ask the question and update the score.
        score += ask_question(
            question,
            correct,
            options,
            explanation
        )
        print("Current Level Score:", score)
    print("\nLevel 2 Score:", score, "/ 50")
    return score

# level 3
def level3():
    print("\n" + "=" * 50)
    print("LEVEL 3: CONTEXT CHALLENGE")
    print("Guess the meaning of the full chat message.")
    print("=" * 50)
    score = 0

    # Randomly select five different context categories
    categories = random.sample(list(contexts.keys()), 5)
    for i in range(5):
        print("\nQuestion", i + 1, "/ 5")
        category = categories[i]
        context = contexts[category]

        # Randomly choose a message, slang, and emoji from the same context
        message = random.choice(context["messages"])
        word = random.choice(list(context["slang"].keys()))
        emoji = random.choice(list(context["emojis"].keys()))
        full_message = message + " " + word + " " + emoji

        # Get the correct meaning
        correct = context["meaning"]

        # Generate multiple-choice answers
        options = context["wrong"].copy()
        options.append(correct)
        random.shuffle(options)

        question = ("What does this chat message mean?\n\n" + full_message + "\n")

        # Explain slang and emoji in this context
        explanation = ("\nSlang: " + word + " = " + context["slang"][word] + "\nEmoji: " + emoji + " = " + context["emojis"][emoji] + "\nContext: " + category + "\nOverall meaning: " + correct)

        # Ask the question and update the score
        score += ask_question(question,correct,options,explanation)
        print("Current Level Score:", score)
    print("\nLevel 3 Score:", score, "/ 50")
    return score

# final result
def show_results(score1, score2, score3):
    total = score1 + score2 + score3
    print("\n" + "=" * 50)
    print("FINAL RESULTS")
    print("=" * 50)
    print("Level 1 - Abbreviations:", score1, "/ 50")
    print("Level 2 - Slang and Emoji:", score2, "/ 50")
    print("Level 3 - Context Challenge:", score3, "/ 50")
    print("\nTotal Score:", total, "/ 150")
    print("\nThank you for playing!")

# main
def main():
    print("=" * 50)
    print("WELCOME TO DECODE THE CHAT!")
    print("A Language Guessing Game")
    print("=" * 50)

    print("\nGame Rules:")
    print("1. The game has three levels.")
    print("2. Each level contains five questions.")
    print("3. Choose A, B, C, or D.")
    print("4. Each correct answer earns 10 points.")
    print("5. The maximum score is 150 points.")
    print("6. Type Q or quit at any time to exit.")

    while True:
        game_input("\nPress Enter to start Level 1 (or Q to quit)...")
        score1 = level1()

        game_input("\nPress Enter to start Level 2 (or Q to quit)...")
        score2 = level2()

        game_input("\nPress Enter to start Level 3 (or Q to quit)...")
        score3 = level3()

        # Display the final results.
        show_results(score1, score2, score3)

        # Ask whether the player wants to play again.
        again = game_input("\nDo you want to play again? (Y/N or Q to quit): ").strip().upper()
        while again not in ["Y", "N"]:
            again = game_input("Please enter Y, N, or Q: ").strip().upper()

        if again == "N":
            print("\nGoodbye!")
            break

# Start the game
try:
    main()
except SystemExit:
    pass
