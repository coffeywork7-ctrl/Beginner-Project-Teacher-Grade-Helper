name = input("Please enter your name: ")

while True:
    student_score = int(input("Congratulations on finishing the test! Please enter your score: "))
                    
    if student_score > 100 or student_score < 0:
        print("Invalid score! Please enter a score between 0 and 100")
    
    elif student_score >= 90:
        print("Excellent result! You are now ready for Grade 3!")
        break
            
    elif student_score >= 70:
        print("Strong result! Look back over these minor mistakes to improve.")
        break
            
    elif student_score >= 50:
        print("Average result! Please review mistakes and retake test.")
        break

    else:
        print("Failed! Please revise the topic in more detail and retake the test.")
            