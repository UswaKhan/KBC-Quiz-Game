# A simple KBC (Kaun Banega Crorepati) quiz game

def kbc():
    questions = [
        {
            "question": "What is the Capital of Pakistan?", 
            "options": ["a. Islamabad", "b. Lahore", "c. Karachi", "d. Peshawar"], 
            "answer": "a"
        },
        
        {
            "question": "Where is Mt. Everst located?", 
            "options": ["a. India", "b. Nepal", "c. China", "d. Bhutan"], 
            "answer": "b"
        },
        
        {
            "question": "Where China is located?", 
            "options": ["a. Europe", "b. Africa", "c. Asia", "d. Australia"], 
            "answer": "c"
        },
        
        {
            "question": "What is the value of Pi?", 
            "options": ["a. 3.41", "b. 2.14", "c. 4.13", "d. 3.14"], 
            "answer": "d"
        },
        
        {
            "question": "Which is the largest country of World?", 
            "options": ["a. Russia", "b. USA", "c. Canada", "d. China"], 
            "answer": "a"
        }
        ]
    
    score = 0    
    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)
        ans = input("Enter your answer: ")
        if ans == q["answer"]:
            print("Correct Answer")
            score += 1
        elif ans == "a" or ans == "b" or ans == "c" or ans == "d":
            print("Wrong Answer")
        else:
            ("Invalid Option")
    print(f"Your total score is {score} out of {len(questions)}")
            
kbc()


