from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Quiz questions and answers data
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Paris", "Madrid", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which language runs in a web browser?",
        "options": ["Java", "C", "Python", "JavaScript"],
        "answer": "JavaScript"
    },
    {
        "question": "Who is the President of the United States (2025)?",
        "options": ["Joe Biden", "Donald Trump", "Barack Obama", "George Bush"],
        "answer": "Joe Biden"
    },
    {
        "question": "What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "Home Tool Markup Language",
            "Hyperlinks and Text Markup Language",
            "Hyper Tool Multi Language"
        ],
        "answer": "Hyper Text Markup Language"
    }
]

@app.route('/', methods=['GET', 'POST'])
def quiz():
    if request.method == 'POST':
        score = 0
        total = len(questions)
        # Get user answers from the form
        for i in range(total):
            user_answer = request.form.get(f'question-{i}')
            correct_answer = questions[i]['answer']
            if user_answer == correct_answer:
                score += 1
        return render_template('result.html', score=score, total=total)

    return render_template('index.html', questions=questions)

if __name__ == '__main__':
    app.run(debug=True)
