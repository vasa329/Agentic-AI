import random
import json
import os

# Student Class
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

# Question Class
class Question:
    def __init__(self, question_id, category, question, options, correct_answer):
        self.question_id = question_id
        self.category = category
        self.question = question
        self.options = options
        self.correct_answer = correct_answer


# Online Examination System
class OnlineExamSystem:
    def __init__(self):
        self.students = {}
        self.questions = []
        self.result_file = "results.json"0

# Student Registration
    def register_student(self):
        try:
            student_id = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            if student_id in self.students:
                print("Student already registered!")
                return
            self.students[student_id] = Student(student_id, name)
            print("Student registered successfully!")
        except Exception as e:
            print("Error:", e)

 # Add Question
    def add_question(self):
        try:
            category = input("Enter Question Category: ")
            question = input("Enter Question: ")
            options = []
            print("Enter 4 options:")
            for i in range(4):
                option = input(f"Option {i + 1}: ")
                options.append(option)
            correct_answer = int(input("Enter correct option number (1-4): ") )
            if correct_answer < 1 or correct_answer > 4:
                raise ValueError("Correct option must be between 1 and 4.")
            question_id = len(self.questions) + 1
            new_question = Question(
                question_id,
                category,
                question,
                options,
                correct_answer
            )

            self.questions.append(new_question)
            print("Question added successfully!")
        except ValueError as e:
            print("Invalid input:", e)
        except Exception as e:
            print("Error:", e)
# View Question Bank
    def view_questions(self):
        if len(self.questions) == 0:
            print("No questions available.")
            return
        print("\n QUESTION BANK")
        for q in self.questions:
            print("\nQuestion ID:", q.question_id)
            print("Category:", q.category)
            print("Question:", q.question)
            for i, option in enumerate(q.options, 1):
                print(f"{i}. {option}")
            print("Correct Answer:", q.correct_answer)

# Start Examination
    def start_exam(self):
        try:
            student_id = input("Enter Student ID: ")
            if student_id not in self.students:
                print("Student not registered!")
                return
            if len(self.questions) < 5:
                print("Minimum 5 questions are required to start the exam.")
                return
            student = self.students[student_id]
# Random Question Selection
            selected_questions = random.sample(self.questions, 5)
            score = 0
            correct_answers = 0
            wrong_answers = 0
            skipped_answers = 0
            print("         ONLINE EXAMINATION")
            print("Student Name:", student.name)
            print("Student ID:", student.student_id)

# Exam Questions
            for number, q in enumerate(selected_questions, 1):
                print("\n-----------------------------------")
                print("Question", number)
                print("Category:", q.category)
                print(q.question)
                for i, option in enumerate(q.options, 1):
                    print(f"{i}. {option}")
                try:
                    answer = int(input("Enter your answer (1-4): "))
                    if answer < 1 or answer > 4:
                        print("Invalid option. Question skipped.")
                        skipped_answers += 1
                        continue

# Answer Validation
                    if answer == q.correct_answer:
                        print("Correct!")
                        score += 1
                        correct_answers += 1
                    else:
                        print("Wrong!")

# Negative Marking
                        score -= 0.25
                        wrong_answers += 1
                except ValueError:
                    print("Invalid input. Question skipped.")
                    skipped_answers += 1
# Prevent negative final score
            if score < 0:
                score = 0

 # Score Calculation
            total_questions = len(selected_questions)
            percentage = (score / total_questions) * 100

 # Result
            if percentage >= 50:
                result = "PASS"
            else:
                result = "FAIL"

            
# Display Result
        
            print("RESULT")
            print("Student Name:", student.name)
            print("Student ID:", student.student_id)
            print("Total Questions:", total_questions)
            print("Correct Answers:", correct_answers)
            print("Wrong Answers:", wrong_answers)
            print("Skipped Questions:", skipped_answers)
            print("Final Score:", score)
            print("Percentage:", round(percentage, 2), "%")
            print("Result:", result)

# Save result
            result_data = {
                "student_id": student.student_id,
                "student_name": student.name,
                "total_questions": total_questions,
                "correct_answers": correct_answers,
                "wrong_answers": wrong_answers,
                "skipped_answers": skipped_answers,
                "score": score,
                "percentage": round(percentage, 2),
                "result": result
            }
            self.save_result(result_data)
        except Exception as e:
            print("Error:", e)

    
# Save Result to File
    def save_result(self, result_data):
        try:
            results = []
            if os.path.exists(self.result_file):
                with open(self.result_file, "r") as file:
                    results = json.load(file)
            results.append(result_data)
            with open(self.result_file, "w") as file:
                json.dump(results, file, indent=4)
            print("\nResult saved successfully!")
        except Exception as e:
            print("Unable to save result:", e)


# Result History
    def result_history(self):
        try:
            if not os.path.exists(self.result_file):
                print("No result history found.")
                return
            with open(self.result_file, "r") as file:
                results = json.load(file)
            if len(results) == 0:
                print("No results available.")
                return
            print("RESULT HISTORY")
            for i, result in enumerate(results, 1):
                print("\nResult", i)
                print("Student ID:", result["student_id"])
                print("Student Name:", result["student_name"])
                print("Score:", result["score"])
                print("Percentage:", result["percentage"], "%")
                print("Result:", result["result"])
        except Exception as e:
            print("Error:", e)


# Main Program

exam_system = OnlineExamSystem()
while True:
    print("\n")
    print("ONLINE EXAMINATION MANAGEMENT SYSTEM")
    print("1. Student Registration")
    print("2. Add Question")
    print("3. View Question Bank")
    print("4. Start Examination")
    print("5. View Result History")
    print("6. Exit")

    try:

        choice = int(input("Enter your choice: "))
        if choice == 1:
            exam_system.register_student()
        elif choice == 2:
            exam_system.add_question()
        elif choice == 3:
            exam_system.view_questions()
        elif choice == 4:
            exam_system.start_exam()
        elif choice == 5:
            exam_system.result_history()
        elif choice == 6:
            print("Thank you for using the Online Examination Management System!")
            break
        else:
            print("Invalid choice. Please select 1-6.")
    except ValueError:
        print("Please enter a valid number.")
