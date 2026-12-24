import ownmath
from ownmath import handle_exception

# print(sqrt(25))
# print(sqrt(0.0001))
# print(sqrt(1e-30))
# print(sqrt(1e30))
# print(sqrt(0))
# print(sqrt(1))
# print(sqrt(2))
# print(sqrt(0.25))
# print(sqrt(5e-324))
# print(sqrt(-25))  # ValueError
# print(sqrt(float("inf")))  # ValueError
# print(sqrt(float("nan")))  # ValueError

print(handle_exception(ownmath.sqrt, 25))
print(handle_exception(ownmath.sqrt, -25))
print(handle_exception(ownmath.div, 10, 0))
print(handle_exception(ownmath.factorial, -5))