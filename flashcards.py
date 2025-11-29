from key_pressed import key_pressed
from clear import clear, clear0
from rich.panel import Panel
from rich.markup import escape
from rich import print
import json


def questions_and_answers():
    flashcards = {}

    while True:
        clear()
        question = input('Question     (q! to exit)\n\n')
        if question == 'q!':
            break
        
        clear()
        answer = input('Answer     (q! to exit)\n\n')
        if answer == 'q!':
            break

        flashcards[question] = answer
    
    return flashcards



def create_flashcards(file=''):
    
    while True: 
        clear()
        file = input('Type a file name for the flashcards: ') + '.json' if file == '' else file
        if file.strip() == '':
            print('[bold red]Error: You can\'t leave this part empty[/bold red]')
        else:
            break

    flashcards = questions_and_answers()

    clear()

    if flashcards:
        with open(file, 'w', encoding='utf-8') as f:
            json.dump(flashcards, f, indent=4, ensure_ascii=False) 
        
        input(f'{file} created successfully!!\n(Enter to continue)' )



def ask_flashcards(file):
   try: 
       with open(file, 'r', encoding='utf-8') as f:
           dict = json.load(f) 
   except:
       print('[bold red]This json file is not valid[/bold red]')
       dict = False
       input()
       return dict


   while dict:
        remove_after = []

        for question in dict:
            show = question

            while True:
                clear0()
                
                current_is_question = show == question
                
                title = 'Question' if current_is_question else 'Answer' 
                subtitle = escape('[enter]Flip flashcard' if current_is_question else '[y]I\'m correct [n]I\'m wrong [enter]Flip flashcard' )
                
                print(Panel(show, subtitle=subtitle, title=title))
                key = key_pressed().lower()
                
                if key == '\r' or key == '\n':
                    show = dict[question] if current_is_question else question
                    continue
                
                elif key == 'y' and not current_is_question:
                    remove_after.append(question)
                    break
                
                elif key == 'n' and not current_is_question:
                    break
                
                else:
                    continue
        
        dict = {question:answer for question, answer in dict.items() if question not in remove_after}
                    


def expand(file):
    new_questions = questions_and_answers()    

    with open(file, 'r', encoding='utf-8') as f:
        dict = json.load(f)
   
    if new_questions:
        for question, answer in new_questions.items():
            dict[question] = answer

    with open(file, 'w', encoding='utf-8') as f:
        json.dump(dict, f, indent=4, ensure_ascii=False)
    
    quant = len(new_questions)
    clear()
    input(f'{file} file expanded successfully with {quant} {'questions' if quant > 1 else 'question'}!\n(enter for continue)' if new_questions else f'{file} expanded without nothing')

if __name__ == '__main__':
    pass

