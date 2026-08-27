QUESTIONS = {
    "easy": [
        {
            "question": "What is the output of 2 + 2?",
            "options": ["3", "4", "5", "6"],
            "answer": "4"
        },
        {
            "question": "Which language is mainly used to style web pages?",
            "options": ["HTML", "CSS", "Python", "SQL"],
            "answer": "CSS"
        },
        {
            "question": "How many bits are in 1 byte?",
            "options": ["4", "8", "16", "32"],
            "answer": "8"
        }
    ],

    "medium": [
        {
            "question": "What is the time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "answer": "O(log n)"
        },
        {
            "question": "Which data structure follows FIFO?",
            "options": ["Stack", "Queue", "Tree", "Graph"],
            "answer": "Queue"
        },
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["function", "define", "def", "func"],
            "answer": "def"
        }
    ],

    "hard": [
        {
            "question": "What is the worst-case time complexity of Quick Sort?",
            "options": ["O(n)", "O(log n)", "O(n log n)", "O(n²)"],
            "answer": "O(n²)"
        },
        {
            "question": "Which traversal of a Binary Search Tree gives sorted order?",
            "options": ["Preorder", "Postorder", "Inorder", "Level order"],
            "answer": "Inorder"
        },
        {
            "question": "What is the space complexity of Merge Sort?",
            "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"],
            "answer": "O(n)"
        }
    ]
}


def get_questions(difficulty):
    return QUESTIONS.get(difficulty, QUESTIONS["easy"])