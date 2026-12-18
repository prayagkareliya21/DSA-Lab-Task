names = ["Rahul","Amit", "Priya", "Neha"]
experience = [3, 5, 1, 4]

n = len(names)

for i in range(n):
    for j in range(n-i-1):
        if names[j] > names[j+1]:
            names[j], names[j+1] = names[j+1], names[j]

for i in range(n):
    for j in range(n-i-1):
        if experience[j] > experience[j+1]:
            experience[j], experience[j+1] = experience[j+1], experience[j]

print("Sorted Names:", names)
print("Sorted Experience:", experience)

# Second Code: 
# https://strada-passo-sera.lexn8.chatgpt.site/
