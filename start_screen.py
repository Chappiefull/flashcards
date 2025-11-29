import os,inquirer
from clear import clear, clear0
from rich import print

from flashcards import create_flashcards, ask_flashcards, expand

identify_jsons = lambda: [json for json in os.listdir('.') if json.endswith('.json')]

def start_screen():
    show_files_directory = True
    while True:
        if show_files_directory and identify_jsons():
            clear()
            questions = [inquirer.List('file', message='Your directory has some json files', choices=identify_jsons() + ['I don\'t wanna any of these'])]
            answer = inquirer.prompt(questions)
            show_files_directory = False
            
            
            if not answer['file'] == 'I don\'t wanna any of these':
                clear()
                file = answer['file']
                questions = [inquirer.List('ask or expand', message=f'What you want to do with {file}?', choices=['Ask', 'Expand'])]
                
                answer = inquirer.prompt(questions)

                if answer['ask or expand'] == 'Ask':
                    ask_flashcards(file)
                else:
                    expand(file)
        
        clear()
        questions = [inquirer.List('create_access', message='What you want to do?', choices=['Ask a existing flashcard', 'Create flashcard', 'Expand flashcard', 'Exit'])]
        answer = inquirer.prompt(questions)
            
        if answer['create_access'] == 'Ask a existing flashcard':    
            clear()

            while True:
                clear()
                questions = [inquirer.List('path', message='Type the path of json file or choose a file that is on your directory', choices=['Type path'] + identify_jsons() + ['Back'])]
                answer = inquirer.prompt(questions)

                if answer['path'] == 'Type path':
                    clear()
                    while True:
                        clear()
                        path = input('Type the json file path or "back" to back: ')
                        
                        if path == 'back':
                            clear()
                            break

                        if not os.path.exists(path) or not path.endswith('.json'):
                            print(f'[bold red]Apparently the path {path} don\'t is valid[/bold red]')
                            input('')
                            continue
                        else:
                            ask_flashcards(path)
                            break
                elif answer['path'] == 'Back':
                    break
                else:
                    ask_flashcards(answer['path'])
                    

        elif answer['create_access'] == 'Create flashcard':
            while True:
                create_flashcards()
                clear()
                show_files_directory = True
                questions = [inquirer.List('repeat', message='Want create another?', choices=['Yes', 'No'])]
                answer = inquirer.prompt(questions)
                
                if answer['repeat'] == 'No':
                    break

        elif answer['create_access'] == 'Expand flashcard':
            while True:
                clear()
                questions = [inquirer.List('Expand', message='Type the path or choose a json file in your dicectory', choices=['Type path'] + identify_jsons() + ['Exit'])]
                answer = inquirer.prompt(questions)

                if answer['Expand'] == 'Exit':
                    break

                elif answer['Expand'] == 'Type path':
                    clear()
                    path = input('Type the path for the json file or "back" for back: ')
                    
                    if path == 'back':
                        break

                    if not os.path.exists(path) or not path.endswith('.json'):
                        print(f'[bold red]Apparently the path {path} is not valid[/bold red]')
                        input()
                    else:
                        expand(path)
                else:
                    expand(answer['Expand'])



        elif answer['create_access'] == 'Exit':
            clear0()
            break

if __name__ == '__main__':
    start_screen()

