
import pandas as pd
from pathlib import Path

questions = [
    # Easy questions
    ("Easy", "What are the attendance requirements for students?"),
    ("Easy", "What are the rules regarding vacation?"),
    ("Easy", "What is the procedure for short leaves?"),
    ("Easy", "Who announces the attendance policy?"),
    ("Easy", "Can undergraduate students take winter vacation?"),
    ("Easy", "Can postgraduate students follow undergraduate vacation rules?"),
    ("Easy", "Does the institute continue activities during vacations?"),
    ("Easy", "Does the Senate mandate a minimum attendance percentage?"),
    ("Easy", "How much course weightage can be assigned to attendance?"),
    ("Easy", "What should students do when they need medical leave?"),

    # Hard questions
    ("Hard", "What happens if a student misses classes regularly?"),
    ("Hard", "Are students required to obtain permission for winter vacation?"),
    ("Hard", "How are medical leaves handled during a semester?"),
    ("Hard", "What happens if a student requires medical leave for a longer period?"),
    ("Hard", "Who is the final approving authority for semester withdrawal?"),
    ("Hard", "What is the difference between vacation rules for undergraduate and postgraduate students?"),
    ("Hard", "When should students inform the Institute about medical leave?"),
    ("Hard", "Can students apply for semester withdrawal for bona fide reasons?"),
    ("Hard", "What are the possible consequences of missing classes during continuous evaluation?"),
    ("Hard", "How does the Academic Calendar affect undergraduate vacation periods?"),

    # Unanswerable questions
    ("Unanswerable", "Who is the Prime Minister of India?"),
    ("Unanswerable", "What is the annual salary of the Director of IIT Hyderabad?"),
    ("Unanswerable", "What is the hostel mess fee for the next academic year?"),
    ("Unanswerable", "Which programming language is best for artificial intelligence?"),
    ("Unanswerable", "What will be the weather in Hyderabad tomorrow?")
]

df = pd.DataFrame(questions, columns=["Category", "Question"])

df["Answer_Correct"] = ""
df["Evidence_Correct"] = ""
df["Hallucination"] = ""
df["Remarks"] = ""

output_path = Path(__file__).parent / "manual_evaluation.csv"

df.to_csv(output_path, index=False)

print("Manual evaluation sheet created successfully!")
print("Total questions:", len(df))
print("Saved at:", output_path)
