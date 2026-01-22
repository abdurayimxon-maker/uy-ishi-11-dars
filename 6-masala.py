def group_by_grade(students):
    result = {}
    
    for name, grade in students.items():
        if grade not in result:
            result[grade] = []
        result[grade].append(name)
    
    return result

students = {'Ali': 5, 'Vali': 4, 'Gulnoza': 5}
print(group_by_grade(students))