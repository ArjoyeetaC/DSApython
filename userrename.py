start= int(input('Enter Start= '))
stop= int(input('Enter Stop= '))

skip= int(input('Enter no. you want to skip= '))
if start>stop:
        print('Invalid Input')
elif skip<=start or skip>=stop:
        print ('Invalid Input: No.not in range')
else:
        for i in range (start,stop):
         if i==skip:
          continue
        print(i)
