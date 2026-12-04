// Question dictionaries from the Python game
const abbreviations = {
    "LOL": {
        "meaning": "Laugh out loud",
        "wrong": [
            "Look over letters",
            "Leave on lunch",
            "Laugh or leave"
        ]
    },
    "BRB": {
        "meaning": "Be right back",
        "wrong": [
            "Better run back",
            "Bring red bags",
            "Be ready before"
        ]
    },
    "IDK": {
        "meaning": "I don't know",
        "wrong": [
            "I do know",
            "I don't knock",
            "I dislike ketchup"
        ]
    },
    "BTW": {
        "meaning": "By the way",
        "wrong": [
            "Behind the wall",
            "Bring the water",
            "Before the weekend"
        ]
    },
    "TBH": {
        "meaning": "To be honest",
        "wrong": [
            "To be helpful",
            "To be heard",
            "Try being humble"
        ]
    },
    "FR": {
        "meaning": "For real",
        "wrong": [
            "Final reminder",
            "Feeling relaxed",
            "Friendly reply"
        ]
    },
    "NGL": {
        "meaning": "Not gonna lie",
        "wrong": [
            "Never gonna leave",
            "Not getting lost",
            "No good luck"
        ]
    },
    "IIRC": {
        "meaning": "If I recall correctly",
        "wrong": [
            "If I respond calmly",
            "I immediately regret commenting",
            "I imagine random consequences"
        ]
    },
    "AFAIK": {
        "meaning": "As far as I know",
        "wrong": [
            "As fast as I know",
            "As funny as I knew",
            "Always find answers in knowledge"
        ]
    },
    "FWIW": {
        "meaning": "For what it's worth",
        "wrong": [
            "Forget what I wrote",
            "Find what I want",
            "For whoever is watching"
        ]
    },
    "ICYMI": {
        "meaning": "In case you missed it",
        "wrong": [
            "I can yield my ideas",
            "I can't yet make it",
            "In class you mentioned it"
        ]
    },
    "IYKYK": {
        "meaning": "If you know, you know",
        "wrong": [
            "If you keep your keys",
            "If you kick your kite",
            "If you know your keywords"
        ]
    },
    "ISTG": {
        "meaning": "I swear to God",
        "wrong": [
            "I started the game",
            "I sent the gift",
            "I saw that group"
        ]
    },
    "WDYM": {
        "meaning": "What do you mean",
        "wrong": [
            "When did you move",
            "Why don't you message",
            "Where did you meet"
        ]
    },
    "SMH": {
        "meaning": "Shaking my head",
        "wrong": [
            "Save my homework",
            "Show me how",
            "Send more hints"
        ]
    }
};

const slang = {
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
};

const emojis = {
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
};

const contexts = {
    "humor": {
        "messages": [
            "That joke was hilarious.",
            "That video was so funny.",
            "I can't stop laughing."
        ],
        "slang": {
            "LOL": "Laugh out loud",
            "LMAO": "Laughing very hard"
        },
        "emojis": {
            "😂": "Expresses laughter",
            "💀": "Means dying of laughter"
        },
        "meaning": "The person finds something extremely funny.",
        "wrong": [
            "The speaker is embarrassed by their own mistake.",
            "The speaker is shocked by unexpected news.",
            "The speaker is laughing politely to hide annoyance."
        ]
    },
    "compliment": {
        "messages": [
            "Your outfit looks amazing.",
            "Your performance was incredible.",
            "You did such a great job."
        ],
        "slang": {
            "You ate": "You did an amazing job",
            "You slayed": "You did extremely well"
        },
        "emojis": {
            "🔥": "Expresses praise",
            "😍": "Expresses admiration"
        },
        "meaning": "The person is giving someone a compliment.",
        "wrong": [
            "The speaker is asking for advice about their own appearance.",
            "The speaker is praising their own achievement.",
            "The speaker is criticizing the other person sarcastically."
        ]
    },
    "trouble": {
        "messages": [
            "I forgot to submit my homework.",
            "I failed my exam.",
            "I missed an important deadline."
        ],
        "slang": {
            "I'm cooked": "I'm in trouble",
            "I'm done": "I'm overwhelmed"
        },
        "emojis": {
            "💀": "Expresses trouble or despair",
            "😭": "Expresses sadness or frustration"
        },
        "meaning": "The person is upset or in trouble.",
        "wrong": [
            "The speaker is relieved that a problem has been solved.",
            "The speaker is joking about someone else’s mistake.",
            "The speaker is annoyed by someone else’s behavior."
        ]
    },
    "surprise": {
        "messages": [
            "I just won a free trip.",
            "My favorite singer is coming here.",
            "I can't believe this happened."
        ],
        "slang": {
            "OMG": "Oh my God",
            "No way": "I can't believe it"
        },
        "emojis": {
            "😱": "Expresses shock",
            "😳": "Expresses surprise"
        },
        "meaning": "The person is surprised or shocked.",
        "wrong": [
            "The speaker expected this news all along.",
            "The speaker doubts that the news is true.",
            "The speaker is thanking someone for a favor."
        ]
    },
    "annoyance": {
        "messages": [
            "My friend canceled our plans again.",
            "The bus is late again.",
            "Someone cut in front of me."
        ],
        "slang": {
            "SMH": "Shaking my head",
            "Bruh": "Expresses disbelief or frustration"
        },
        "emojis": {
            "🙄": "Expresses annoyance",
            "😒": "Expresses dissatisfaction"
        },
        "meaning": "The person is annoyed or frustrated.",
        "wrong": [
            "The speaker is worried about their own mistake.",
            "The speaker is amused by the repeated situation.",
            "The speaker is relieved the situation is over."
        ]
    },
    "gratitude": {
        "messages": [
            "You covered my shift.",
            "You sent me the notes.",
            "You helped me move."
        ],
        "slang": {
            "TYSM": "Thank you so much",
            "You’re a real one": "You are a reliable friend"
        },
        "emojis": {
            "🙏": "Gratitude",
            "❤️": "Warm appreciation"
        },
        "meaning": "The speaker is thanking someone for their help.",
        "wrong": [
            "The speaker is asking someone for another favor.",
            "The speaker is apologizing for not helping.",
            "The speaker is congratulating someone on a personal achievement."
        ]
    }
};

// Game variables
const titles = ["Abbreviations", "Slang and Emoji", "Context Challenge"];
let level = 0;
let index = 0;
let scores = [0, 0, 0];
let questions = [];
let answered = false;

function shuffle(array) {
    for (let i = array.length - 1; i > 0; i--) {
        let j = Math.floor(Math.random() * (i + 1));
        let temp = array[i];
        array[i] = array[j];
        array[j] = temp;
    }
    return array;
}

function sample(array, count) {
    return shuffle(array.slice()).slice(0, count);
}

function choice(array) {
    return array[Math.floor(Math.random() * array.length)];
}

function makeQuestion(text, correct, wrong, explanation) {
    return {text: text, correct: correct, options: shuffle([...wrong, correct]), explanation: explanation};
}

// Level 1: five different abbreviations
function level1() {
    let result = [];
    let words = sample(Object.keys(abbreviations), 5);
    for (let word of words) {
        let data = abbreviations[word];
        result.push(makeQuestion("What does " + word + " commonly stand for in online chats?", data.meaning, data.wrong, word + " stands for " + data.meaning + "."));
    }
    return result;
}

// Level 2: random slang or emoji, without repeated questions
function level2() {
    let result = [];
    let slangWords = shuffle(Object.keys(slang));
    let emojiWords = shuffle(Object.keys(emojis));
    for (let i = 0; i < 5; i++) {
        let type = choice(["slang", "emoji"]);
        let dictionary = type === "slang" ? slang : emojis;
        let word = type === "slang" ? slangWords.pop() : emojiWords.pop();
        let correct = dictionary[word];
        let wrong = sample(Object.values(dictionary).filter(meaning => meaning !== correct), 3);
        let text = type === "slang" ? "What does the slang '" + word + "' commonly mean online?" : "What is a common online meaning of " + word + "?";
        result.push(makeQuestion(text, correct, wrong, word + " can mean " + correct + ". Its meaning may depend on context."));
    }
    return result;
}

// Level 3: five different contexts, with random combinations
function level3() {
    let result = [];
    let categories = sample(Object.keys(contexts), 5);
    for (let category of categories) {
        let context = contexts[category];
        let message = choice(context.messages);
        let word = choice(Object.keys(context.slang));
        let emoji = choice(Object.keys(context.emojis));
        let fullMessage = message + " " + word + " " + emoji;
        let explanation = "Slang: " + word + " = " + context.slang[word] + "\nEmoji: " + emoji + " = " + context.emojis[emoji] + "\nContext: " + category + "\nOverall meaning: " + context.meaning;
        result.push(makeQuestion("What does this chat message mean?\n\n" + fullMessage, context.meaning, context.wrong, explanation));
    }
    return result;
}

function showScreen(name) {
    for (let screen of ["start", "game", "result"]) {
        document.getElementById(screen + "-screen").hidden = screen !== name;
    }
}

function startGame() {
    level = 0;
    scores = [0, 0, 0];
    startLevel();
}

function startLevel() {
    index = 0;
    if (level === 0) questions = level1();
    else if (level === 1) questions = level2();
    else questions = level3();
    showScreen("game");
    document.getElementById("level-title").textContent = "Level " + (level + 1) + ": " + titles[level];
    showQuestion();
}

function showQuestion() {
    answered = false;
    let q = questions[index];
    document.getElementById("progress").textContent = "Question " + (index + 1) + " / 5";
    document.getElementById("progress-bar").value = level * 5 + index + 1;
    document.getElementById("score").textContent = "Level Score: " + scores[level];
    document.getElementById("question").textContent = q.text;
    document.getElementById("feedback").textContent = "";
    document.getElementById("next-button").hidden = true;
    let container = document.getElementById("options");
    container.innerHTML = "";
    for (let i = 0; i < q.options.length; i++) {
        let button = document.createElement("button");
        button.textContent = ["A", "B", "C", "D"][i] + ". " + q.options[i];
        button.onclick = function () { checkAnswer(i); };
        container.appendChild(button);
    }
}

function checkAnswer(selected) {
    if (answered) return;
    answered = true;
    let q = questions[index];
    let correct = q.options[selected] === q.correct;
    if (correct) scores[level] += 10;
    let buttons = document.querySelectorAll("#options button");
    for (let i = 0; i < buttons.length; i++) {
        buttons[i].disabled = true;
        if (q.options[i] === q.correct) buttons[i].classList.add("correct");
        else if (i === selected) buttons[i].classList.add("incorrect");
    }
    document.getElementById("feedback").textContent = (correct ? "Correct! +10 points" : "Incorrect!") + "\nCorrect answer: " + q.correct + "\n" + q.explanation;
    document.getElementById("score").textContent = "Level Score: " + scores[level];
    let next = document.getElementById("next-button");
    next.textContent = index === 4 ? "View Results" : "Next Question";
    next.hidden = false;
}

function nextQuestion() {
    if (!answered) return;
    index++;
    if (index < 5) showQuestion();
    else showResults();
}

function showResults() {
    showScreen("result");
    let final = level === 2;
    document.getElementById("result-title").textContent = final ? "Final Results" : "Level " + (level + 1) + " Completed!";
    let results = document.getElementById("results");
    results.innerHTML = "";
    function addResult(text) {
        let p = document.createElement("p");
        p.textContent = text;
        results.appendChild(p);
    }
    if (final) {
        for (let i = 0; i < 3; i++) addResult("Level " + (i + 1) + " - " + titles[i] + ": " + scores[i] + " / 50");
        addResult("Total Score: " + (scores[0] + scores[1] + scores[2]) + " / 150");
    } else addResult("Your Score: " + scores[level] + " / 50");
    document.getElementById("continue-button").textContent = final ? "Play Again" : "Start Level " + (level + 2);
}

function continueGame() {
    if (level === 2) startGame();
    else { level++; startLevel(); }
}

function quitGame() {
    showScreen("start");
}
