student_ids = [104, 108, 112, 116, 120, 124, 128, 132]
def linear_search(number, target):
    for index, num in enumerate(number):
        if num == target:
            return index
    return -1

print(linear_search(student_ids, 103))