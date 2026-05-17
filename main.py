from pathlib import Path
import os
def readfilenadfolder():
    path = Path('')
    files = list(path.rglob('*'))
    for j, files in enumerate(files):
        print(f'{j+1} : {files}')

def createfile():
    try:
        readfilenadfolder()
        name = input('File name: ')
        p = Path(name)
        if not p.exists():
            with open(p, 'w') as f:
                changes = input('what needs to change in it: ')
                f.write(changes)
                print(f'file changes successfully changes in {p}')
        else:
            print(f'{p} already exists here')
    except Exception as err:
        print(f'this is an unknown error {err}')

def readfile():
    try:
        readfilenadfolder()
        file = input('File name Please: ')
        p = Path(file)
        if p.exists() and p.is_file():
            with open(p, 'r') as f:
                read = f.read()
                print(read)
            print('File readed successfully')
        else:
            print(f'{p} file doesnt exists ')
    except Exception as err:
        print(f'An unknown error occured {err}')
def updatefile():
    readfilenadfolder()
    name = input('Filename please: ')
    p = Path(name)
    if p.exists() and p.is_file():
        print('press 1 for renaming')
        print('press 2 for overwriting')
        print('press 3 for appending')
        res = int(input('Select option: '))
        if res == 1:
            rename = input('tell the new name: ')
            p2 = Path(rename)
            p.rename(p2)
        elif res == 2:
            with open(p, 'w') as ow:
                changes = input('Changes please: ')
                ow.write(changes)
        elif res == 3:
            with open(p, 'a') as ap:
                append = input('Changes please: ')
                ap.write(' '+append)
    else:
        print(f'{p} is not file')
def delete():
    readfilenadfolder()
    name = input('Filename which needs to be deleted: ')
    p = Path(name)
    if p.exists() and p.is_file():
        os.remove(p)
        print('File removed successfully')
    else:
        print('File doesnt exists')


print("press 1 for creating an file")
print("press 2 for reading an file")
print("press 3 for updating an file")
print("press 4 for deletion an file")
 
check = int(input("please tell you response :- "))

if check == 1:
    createfile() 
if check == 2:
    readfile()
if check == 3:
    updatefile()
if check == 4:
    delete()