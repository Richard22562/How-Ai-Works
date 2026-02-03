import colorama
from colorama import Fore,Style
from textblob import TextBlob

colorama.init()
print(f"{Fore.CYAN} Welcome to Sentiment Spy {Style.RESET_ALL}")
Name=input(f"{Fore.MAGENTA}Enter name here: {Style.RESET_ALL}").strip()
if not Name:
    Name="Anonymous"
conversation_history=[]
print(f"{Fore.YELLOW}Hello {Name}\n Type a scentence and i will analyze it and give you the sentiment {Style.RESET_ALL}")
print(f"{Fore.CYAN} type {Fore.RED} 'QUIT'{Fore.CYAN} to exit {Style.RESET_ALL}")

while True:
    user_input=input(f"{Fore.GREEN} You: {Style.RESET_ALL}").strip()
    if not user_input:
        print(f"{Fore.YELLOW}Please enter a valid command{Style.RESET_ALL}")
        continue
    if user_input.lower()=='quit':
        print(f"{Fore.BLUE} Thank you {Name}. See you next time {Style.RESET_ALL}")
        break
    polarity=TextBlob(user_input).sentiment.polarity
    if polarity>0.25:
        sentiment="Positive"
        color=Fore.GREEN
    elif polarity<-0.25:
        sentiment="Negative"
        color=Fore.RED
    else:
        sentiment="Neutal"
        color=Fore.YELLOW
    print(f"{color}{sentiment} Sentiment Detecterd" f"Polarity {polarity:.2f}{Style.RESET_ALL}")