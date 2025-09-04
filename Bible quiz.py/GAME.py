import random

questions = [
    {
        "question": "Who built the ark?",
        "options": ["A) Noah", "B) Moses", "C) Abraham", "D) David"],
        "answer": "A"
    },
    {
        "question": "Where was Jesus born?",
        "options": ["A) Nazareth", "B) Bethlehem", "C) Jerusalem", "D) Capernaum"],
        "answer": "B"
    },
    {
        "question": "Who was thrown into the lions’ den?",
        "options": ["A) Joseph", "B) Daniel", "C) Samson", "D) Jonah"],
        "answer": "B"
    },
    {
        "question": "What was Jesus’ first recorded miracle?",
        "options": ["A) Feeding 5,000", "B) Walking on water", "C) Healing a leper", "D) Turning water into wine"],
        "answer": "D"
    },
    {
        "question": "Who led the Israelites out of Egypt?",
        "options": ["A) Aaron", "B) Joshua", "C) Moses", "D) Caleb"],
        "answer": "C"
    },
    {
        "question": "Who defeated Goliath?",
        "options": ["A) Saul", "B) Jonathan", "C) David", "D) Samuel"],
        "answer": "C"
    },
    {
        "question": "Which is NOT a Fruit of the Spirit?",
        "options": ["A) Love", "B) Patience", "C) Pride", "D) Gentleness"],
        "answer": "C"
    },
    {
        "question": "Which apostle denied Jesus three times?",
        "options": ["A) John", "B) James", "C) Peter", "D) Andrew"],
        "answer": "C"
    },
    {
        "question": "Who was the mother of Samuel?",
        "options": ["A) Sarah", "B) Rebekah", "C) Hannah", "D) Elizabeth"],
        "answer": "C"
    },
    {
        "question": "What is the last book of the Bible?",
        "options": ["A) Jude", "B) Revelation", "C) Malachi", "D) Acts"],
        "answer": "B"
    },
    {
        "question": "Which prophet was swallowed by a great fish?",
        "options": ["A) Jonah", "B) Hosea", "C) Micah", "D) Amos"],
        "answer": "A"
    },
    {
        "question": "The Beatitudes are found in which chapter?",
        "options": ["A) Matthew 5", "B) Matthew 10", "C) Luke 24", "D) John 3"],
        "answer": "A"
    },
    {
        "question": "Who was the first king of Israel?",
        "options": ["A) Saul", "B) David", "C) Solomon", "D) Jeroboam"],
        "answer": "A"
    },
    {
        "question": "How many days and nights did it rain during the Flood?",
        "options": ["A) 7", "B) 30", "C) 40", "D) 70"],
        "answer": "C"
    },
    {
        "question": "Which city’s walls fell after Israel marched around it?",
        "options": ["A) Ai", "B) Jericho", "C) Nineveh", "D) Babylon"],
        "answer": "B"
    },
    {
        "question": "Who interpreted Pharaoh’s dreams about famine?",
        "options": ["A) Daniel", "B) Joseph", "C) Moses", "D) Nehemiah"],
        "answer": "B"
    },
    {
        "question": "Which apostle had been a tax collector?",
        "options": ["A) Thomas", "B) Philip", "C) Matthew", "D) Bartholomew"],
        "answer": "C"
    },
    {
        "question": "What is the shortest verse in the Bible?",
        "options": ["A) Rejoice always", "B) Pray without ceasing", "C) God is love", "D) Jesus wept"],
        "answer": "D"
    },
    {
        "question": "Who wrote most of the Psalms?",
        "options": ["A) Moses", "B) Asaph", "C) Solomon", "D) David"],
        "answer": "D"
    },
    {
        "question": "Who is called the ‘father of faith’?",
        "options": ["A) Jacob", "B) Abraham", "C) Isaac", "D) Noah"],
        "answer": "B"
    },
    {
        "question": "Where did Elijah confront the prophets of Baal?",
        "options": ["A) Mount Sinai", "B) Mount Carmel", "C) Mount Zion", "D) Mount Hermon"],
        "answer": "B"
    },
    {
        "question": "In which book are the Ten Commandments first given?",
        "options": ["A) Genesis", "B) Exodus", "C) Leviticus", "D) Deuteronomy"],
        "answer": "B"
    },
    {
        "question": "Who replaced Judas Iscariot?",
        "options": ["A) Barnabas", "B) Silas", "C) Matthias", "D) Mark"],
        "answer": "C"
    },
    {
        "question": "Who baptized Jesus?",
        "options": ["A) Peter", "B) John the Baptist", "C) James", "D) Nicodemus"],
        "answer": "B"
    },
    {
        "question": "What was the apostle Paul’s original name?",
        "options": ["A) Simeon", "B) Saul", "C) Stephen", "D) Apollos"],
        "answer": "B"
    }
]

random.shuffle(questions)

score = 0

print("Welcome to the Bible Quiz Game by Chukwudumebi!")
print("Type A, B, C, or D to answer.\n")

for i, q in enumerate(questions, 1):
    print(f"Q{i}: {q['question']}")
    for option in q["options"]:
        print(option)
    user_answer = input("Your answer: ").strip().upper()

    if user_answer == q["answer"]:
        print("Correct, i always beleived you could do it!\n")
        score += 1
    else:
        print(f"Wrong! Correct answer is {q['answer']}. Nice try\n")

print(f"Game Over! Your final score is {score}/{len(questions)} thanks for playing. God bless you")
