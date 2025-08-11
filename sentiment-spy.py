import colorama 
from colorama import Fore,Style
from textblob import TextBlob
colorama.init()
print(f'{Fore.CYAN}Welcome to sentiment spy{Style.RESET_ALL}')
user_input=input(f'{Fore.MAGENTA}Please enter your name:\n{Style.RESET_ALL}').strip()
if not user_input:
    user_input='Mystery Agent'
conversation_history=[]
print('Hello agent',user_input)
print('Type a sentence, I will analyse your sentence with TextBlob and show you the sentiment')
print('Type reset,history or exit to quit.')
while True:
    user=input().strip()
    if not user:
        print('Please enter some text ar a valid command.')
        continue
    if user.lower()=='exit':
        print('Exiting...',user_input)
        break
    elif user.lower()=='reset':
        conversation_history.clear()
        print('All converation history cleared!')
        continue
    elif user.lower()=='history':
        if not conversation_history:
            print('No converation history yet')
        else:
            print('Converation history')
            for idx,(text,polarity,sentiment_type) in enumerate(conversation_history,start=1):
                if sentiment_type=='Positve':
                    color=Fore.GREEN
                elif sentiment_type=='Negative':
                    color=Fore.RED
                else:
                    color=Fore.YELLOW
                print(f'{idx}.{color}{text}'f'{polarity:2f},{sentiment_type}')
        continue
    polarity=TextBlob(user).sentiment.polarity
    if polarity>0.25:
        sentiment_type='Positive'
        color=Fore.GREEN
    elif polarity<-0.25:
        sentiment_type='Negative'
        color=Fore.RED
    else:
        sentiment_type='Neutral'
        color=Fore.YELLOW
    conversation_history.append((user,polarity,sentiment_type))
    print(f'{color}{sentiment_type} sentiment detected!' f'(polarity:{polarity:.2f})')
        
        