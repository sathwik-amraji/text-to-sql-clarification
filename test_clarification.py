
from modules.clarification import check_clarification


# Test 1
question1 = "Show employees with high salaries"

result1 = check_clarification(question1)

print("Test 1:")
print(result1)


# Test 2
question2 = "Show employees earning above 40000"

result2 = check_clarification(question2)

print("\nTest 2:")
print(result2)
