# ass4

# import ai library for constraint satisfaction problems (CSP) for timetable
from constraint import Problem, AllDifferentConstraint

# library installation command


problem = Problem()
# decalre variables,domains and constraints for timetable
classes = ["AI", "ML", "OS"]
timeslots = ["9AM", "10AM", "11AM", "1PM"]

# add variables and their domains
classV = {
    'AI': "MR_RVSIR",
    'ML': "MR_MVSIR",
    'OS': "MR_OVSIR",
}

for cls in classes:
    problem.addVariable(cls, timeslots)

# add constraint that all classes must be in different timeslots
problem.addConstraint(AllDifferentConstraint(), classes)

# get solutions
solutions = problem.getSolutions()

print(f"Total solutions found: {len(solutions)}\n")
for i, solution in enumerate(solutions, 1):
    print(f"Solution {i}:")
    for cls, time in solution.items():
        print(f"  {cls} ({classV[cls]}): {time}")
    print()

# expected output:
