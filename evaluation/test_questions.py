
easy_questions = [
    "What are the attendance requirements for students?",
    "What are the rules regarding vacation?",
    "What is the procedure for short leaves?",
    "Who announces the attendance policy?",
    "Can undergraduate students take winter vacation?",
    "Can postgraduate students follow undergraduate vacation rules?",
    "Does the institute continue activities during vacations?",
    "Does the Senate mandate a minimum attendance percentage?",
    "How much course weightage can be assigned to attendance?",
    "What should students do when they need medical leave?"
]

hard_questions = [
    "What happens if a student misses classes regularly?",
    "Are students required to obtain permission for winter vacation?",
    "How are medical leaves handled during a semester?",
    "What happens if a student requires medical leave for a longer period?",
    "Who is the final approving authority for semester withdrawal?",
    "What is the difference between vacation rules for undergraduate and postgraduate students?",
    "When should students inform the Institute about medical leave?",
    "Can students apply for semester withdrawal for bona fide reasons?",
    "What are the possible consequences of missing classes during continuous evaluation?",
    "How does the Academic Calendar affect undergraduate vacation periods?"
]

unanswerable_questions = [
    "Who is the Prime Minister of India?",
    "What is the annual salary of the Director of IIT Hyderabad?",
    "What is the hostel mess fee for the next academic year?",
    "Which programming language is best for artificial intelligence?",
    "What will be the weather in Hyderabad tomorrow?"
]

# Combine all questions
all_questions = (
    easy_questions
    + hard_questions
    + unanswerable_questions
)

print("Total easy questions:", len(easy_questions))
print("Total hard questions:", len(hard_questions))
print("Total unanswerable questions:", len(unanswerable_questions))
print("Total evaluation questions:", len(all_questions))
