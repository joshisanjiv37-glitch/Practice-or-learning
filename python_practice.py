marks = {"Ram": 75, "Sita": 88, "Hari": 60}
top_name = ""
top_marks = 0

for name, score in marks.items():
    if score > top_marks:
        top_name = name
        top_marks = score

print(top_name, top_marks)   