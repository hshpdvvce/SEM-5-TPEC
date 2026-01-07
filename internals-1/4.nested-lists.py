num = int(input())
l = []
for i in range(num):
    name = input()
    score = float(input()) # Using float as in the original problem
    l.append([name, score])

# --- Start of the expanded logic ---

# 1. Get all scores into a list
all_scores = []
for student_data in l:
    score_value = student_data[1]
    all_scores.append(score_value)

# 2. Get unique scores using a set
unique_scores = set(all_scores)

# 3. Sort the unique scores
sorted_scores = sorted(list(unique_scores))

# 4. Get the second lowest score
second_lowest_score = sorted_scores[1]

# 5. Find all students with that score
second_lowest_students = []
for student_data in l:
    name = student_data[0]
    score = student_data[1]
    if score == second_lowest_score:
        second_lowest_students.append(name)

# 6. Sort the final list of names and print them
sorted_names = sorted(second_lowest_students)
for name in sorted_names:
    print(name)



## ALTERNATIVE SYNTAX ##

# students = []
# for _ in range(int(input())):
#     name = input()
#     score = float(input())
#     students.append([name, score])
    
# scores = sorted(set([score for name, score in students]))
    
# second_lowest_score = scores[1]
    
# second_lowest_students = [name for name, score in students if score == second_lowest_score]
    
# print('----OUTPUT----')
# for student in sorted(second_lowest_students):
#     print(student)