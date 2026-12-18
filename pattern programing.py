# addino python
#pattern programing=#1 star pattern
                    #2 number pattern
                    #3charachter pattern
#outer lopp for i= row
#inner loop for j= column

for i in range(1,6):
    for j in  range(1,6):
        if j==1:
            print(" * "  ,end='  ')
        elif j==2:
            print(" @ "  ,end='  ')
        elif j==3:
            print(" * "  ,end='  ')
        elif i==4:
            print(" @ "  ,end='  ')
        
        elif j==4:
            print(" * "  ,end='  ')
        elif i==5:
            print(" @ "  ,end='  ')
        
        else:
            print(" & "  ,end=' ')
    print()
        
        






print("++++============= pattern 1=============")

for i in range(1,6):
    for j in range(1,6):
        if j == 1:
            print(" @"  ,end='  ')
        elif j==2:
            print(" ! " ,end='  ')
        elif j==3:
            print(" $ " ,end='  ')
        elif j==4:
            print(" & " ,end='  ')
        else:
            print(" * " ,end='  ')
    print()

