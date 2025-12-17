d = {'name' : 'An', 'major' : 'CS'}
d['year'] = 3
print(d['year'])
print(d['name'])
print(d['major'])
def count_char(s):
    count = {}
    for i in s : 
        if i in count : 
            count[i] += 1
        else:
            count[i] = 1
    return count
s = d
dapan = count_char(s)
print(dapan)


