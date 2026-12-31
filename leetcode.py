score = input("Scorecard :")

sum_A = 0 
sum_B = 0
target = 11
for i in range(len(score)-1):
    current_char = score[i]
    next_char = score[i+1]
    if current_char.isalpha():
        if current_char == "A":
            sum_A = sum_A + int(next_char)
        else:
            current_char == "B"
            sum_B = sum_B + int(next_char)

while sum_A or sum_B == target :        
    if sum_A > sum_B :
        print("A")
    else:
        print("B")

    break;


    





