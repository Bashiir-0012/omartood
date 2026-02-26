# 3) Lists
subjects = ["Math", "History", "Biology", "Physics"]

subjects.append("Computer Science")
subjects.insert(1, "English")
subjects.remove("History")

last_subject = subjects.pop()
subjects.sort()

print("Final subjects:", subjects)
print("Last subject:", last_subject)
