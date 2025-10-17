mail= input('Enter your E-Mail ID: ').swapcase() #converts to lower case

if '@' in mail:
    print (mail)
else:
    print('Invalid Mail')

    '''
    mail.lower()
    mail.upper() #Capitalizes entire String
    mail.capitalize() #capitalizes first letter of word
    mail.title() #capitalized first letter of every word in a string 
    mail.swapcase() #inverses lowers and uppers
    '''