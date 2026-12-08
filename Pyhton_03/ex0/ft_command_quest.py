import sys

print("=== Command Quest ===")
arg_v = sys.argv
arg_c = len(arg_v)
if (arg_c == 1):
    print(f"Program name: {arg_v[0]}")
    print("No arguments provided!")
    print(f"Total arguments: {arg_c}")
elif (arg_c > 1):
    print(f"Program name: {arg_v[0]}")
    print(f"arguments recieved: {arg_c - 1}")
    count = 0
    for arg in arg_v:
        print(f"Argument {count}: {arg}")
        count += 1
    print(f"Total arguments: {arg_c}")
