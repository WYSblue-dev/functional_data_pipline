students = [
    {"name": "Alice Johnson", "grade": 92, "status": "active"},
    {"name": "bob smith", "grade": 55, "status": "active"},
    {"name": "Charlie Brown", "grade": 78, "status": "inactive"},
    {"name": "diana prince", "grade": 88, "status": "active"},
    {"name": "Eve Wilson", "grade": 45, "status": "active"},
    {"name": "Frank Castle", "grade": 71, "status": "inactive"},
    {"name": "grace hopper", "grade": 99, "status": "active"},
]


def clean_name(student):
    """Return a new dict with the name title-cased. Does NOT modify the original."""
    # uses unpacking to be able to access and change a particular value of the
    # dictionary passed. Will be used with a list later.
    return {**student, "name": student["name"].title()}


# uses the list comprehension to loop through students and perform the data
# changes that we want to take place. Isn't this the same as the clean_name
# function?
cleaned = [{**s, "name": s["name"].title()} for s in students]

# list comprehension to again but to filter to create a list of only students
# that are active.
active = [s for s in cleaned if s["status"] == "active"]
# 5 students remain (Charlie and Frank are inactive)


# define another function but whos purpose is to apply a function to all pairs
# we access via the unpacking and then create a new key(result) then assign
# a value based on a condition. This is a mapping and a filter. The condition
# is the filter where the mapping is the process being applied to all of the
# pairs of key values.
def classify(student):
    """Add a 'result' field based on grade."""
    return {**student, "result": "pass" if student["grade"] >= 60 else "fail"}


classified = [classify(s) for s in active]


from functools import reduce

# lambda here has 2 args that it uses to assign values to add
# then our classified is a list of is a list of dictionaries based on who is
# active.
# what is the 0 here for?
total = reduce(lambda acc, s: acc + s["grade"], classified, 0)
avg = total / len(classified)
print(f"Average grade (active): {avg:.1f}")  # 75.8

passing = len([s for s in classified if s["result"] == "pass"])
failing = len(classified) - passing
print(f"Passing: {passing}, Failing: {failing}")  # Passing: 3, Failing: 2

result = [
    classify({**s, "name": s["name"].title()})
    for s in students
    if s["status"] == "active"
]

for student in result:
    print(f"  {student['name']}: {student['grade']} ({student['result']})")
