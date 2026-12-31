student_score = [84, 93, 72, 85,45]
total_score = 0
highest_score = student_score[0]
for score in student_score:
    total_score += score
    if score > highest_score:
        highest_score = score
    print(score)
average = total_score / len(student_score)
student_score.append(500)
print(total_score)
print(average)
print(highest_score)
print(student_score)
print(5/2)