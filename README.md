# Flashcards program

## What does it do?
* Creates flashcards and saves them in a JSON file
* Asks the flashcard questions in a JSON using spaced repetition
* Expands the number of questions contained in a JSON file

<br>

## How to use?
 **Install the dependencies that are in `requirements.txt`**

```
pip install -r requirements.txt
```
>The dependencies are just `inquirer` and `rich`

<br>

**Run the `main.py` file**

```
python main.py
```
<br>

## Also, you can run using arguments:

### Create
```
python main.py -c filename.json
```
or 
```
python main.py --create filename.json
```

<br>

### Ask
```
python main.py -a filename.json
``` 
or 
```
python main.py --ask filename.json
```

<br>

### Expand
```
python main.py -e filename.json
``` 
or 
```
python main.py --expand filename.json
```
<br>

>You can use -h or --help for show the options too

<br>
<br>

# **Recomendation for linux users**

## You can compile this program and use on your shell

* Install PyInstaller
```
pip install PyInstaller 
```

<br>

* Compile the flashcard program using PyInstaller

```
python -m PyInstaller --onefile --copy-metadata=readchar main.py
```

<br>

* Rename and move the binary
```
cd dist
mv main flashcards
sudo cp flashcards /usr/local/bin/
```
<br>

Now you can type `flashcards` on your terminal and use anywhere on your system




