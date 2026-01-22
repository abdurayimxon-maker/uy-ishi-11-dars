def average_scores(students):
    result = []
    
    for name, scores in students:
        avg = round(sum(scores) / len(scores), 2)
        result.append([name, avg])
    
    return result

students = [['Ali', [5, 4, 3]], ['Gulnoza', [4, 4, 5]]]
print(average_scores(students))