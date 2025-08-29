import random
chances = 5
try:
    while chances<=5:
        secret = random.randint(0,100)
        guess = int(input('Guess a number from 0 to 100'))
        chances-=1
        if chances==0:
          print(f'Number of tries exhausted. The secret number is {secret}')
          break 

























#         if guess>100 or guess<0:
#             print(f'Number not in range. {chances} tries remaining')
#             continue
#         elif guess<secret:
#            print(f'Too low step up. {chances} tries remaining')
#            continue
#         elif guess>secret:
#                 print(f'Too high, a bit lower I might suggest. {chances} tries remaining')
#                 continue 
#         else:
#                 guess==secret
#                 print('Yayy! Good guess')
#         break
        
# except ValueError:
    # print('Off radar')
