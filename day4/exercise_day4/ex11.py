#
print("\nWelcome to Tamilore Triangle Analyer")

#
side_lengths = float(input("How many side of the triangle are equal?: "))

if side_lengths == 3:
    print("\nHello User's,Based on your given data above here's your answer...🙏🏾Thank you. ")
    print("---------EQUILATERAL-----------")
elif side_lengths == 2:
    print("\nHello User's,Based on your given data above here's your answer...🙏🏾Thank you. ")
    print("-----------ISOSCELES------------")
elif side_lengths == 0:
    print("\nHello User's,Based on your given data above here's your answer...🙏🏾Thank you. ")
    print("-------------SCALENE------------")
else:
    print("\nTHIS IS NOT A TRIANGLE. 😂 Impossible to FORM.")
    print("Go learn about triangle, and come back next week.🙋🏾‍♂️👋🏾")

