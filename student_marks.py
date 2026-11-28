import sys

name = input("Enter student Name:")
print("Enter student Marks:")

M1 = int(sys.argv[1])
M2 = int(sys.argv[2])
M3 = int(sys.argv[3])
M4 = int(sys.argv[4])
M5 = int(sys.argv[5])

total = M1 + M2 + M3 + M4 + M5
percentage = total / 500 * 100

print("Student Name:", name)

if M1 >= 35 and M2 >= 35 and M3 >= 35 and M4 >= 35 and M5 >= 35:
    print("PASS")
else:
    print("FAIL")

print("Total Marks:", total)
print("Percentage:", percentage)
print("Results:")
