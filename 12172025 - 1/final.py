students = {'S001': {'name': 'An', 'score': 8.5}, "S002": {'name': 'Binh' ,'score': 9.0}} 
students['S003'] = {'name': 'chi','score':7.5}
for sid, info in students.items():
    print(sid, info['name'], info['score'])
    total = 0
for info in students.values():
    total += info['score']

avg = total / len(students)
print(avg)
