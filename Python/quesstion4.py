marks={
    "rahul":85,
    "priya":90,
    "rohan":65,
}

for student,score in marks.items():
    if score>75:
        print(student,"-pass")
    else:
        print(student,"-fail")