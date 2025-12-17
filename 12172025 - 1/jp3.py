def mam(values):
    return (min(values), max(values))

scores = [9.5, 8.0, 7.0, 10.0]
result = mam(scores)
print(result)
min_score, max_score = result
print("Max:", max_score)
print("Min:", min_score)
