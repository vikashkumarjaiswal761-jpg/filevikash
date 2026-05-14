

# #Project - CRUD Operations
# """
# try
# except
# """
# from pathlib import Path
# import os #Operating System

# def readfileandfolder():
#         try:
#             p = Path('')
#             items = list(p.rglob('*'))
#             for index , file in enumerate(items):
#                 print(f'{index+1} - {file}')
#         except Exception as e:
#             print(e)


# def create_file():
#     try:
#         readfileandfolder()
#         # C:\Users\tanis\Desktop\File Handling\hello.txt
#         file_name = input('Enter name of your file: ')
#         p = Path(file_name)
#         if p.exists():
#             print('FILE ALREADY EXISTS')
#         else:
#             with open(file_name,'w') as file:
#                 content = input('Enter your file content: ')
#                 file.write(content)
#                 print('FILE ADDED!')
    
#     except Exception as e:
#         print(e)

# def read_file():
#     try:
#         readfileandfolder()
#         file_name = input('Enter name of your file: ')
#         p = Path(file_name)
#         if p.exists():
#             with open(file_name,'r') as file:
#                 print(file.read())
#         else:
#             print('FILE NOT FOUND!')
#     except Exception as e:
#         print(e)



# def update_file():
#     try:
#         readfileandfolder()
#         file_name = input('Enter name of your file: ')
#         p = Path(file_name)
#         if p.exists():
#             print('Press 1 to overwrite the content')
#             print('Press 2 to append new content')
            
#             option = int(input('Enter your choice for updating a file: '))
#             if option == 1:
#                 with open(file_name,'w') as file:
#                     content = input('Enter your content: ')
#                     file.write(content)
#                     print('CONTENT CHANGED...') 

#             elif option == 2:
#                 with open(file_name,'a') as file:
#                     content = input('Enter your content: ')
#                     file.write(content)
#                     print('CONTENT CHANGED...') 
            
#             else:
#                 print("INVALID INPUT")
#         else:
#             print("FILE DOES NOT EXISTS!")
    
#     except Exception as e:
#         print(e)

# def delete_file():
#     readfileandfolder()
#     file_name = input('Enter name of your file: ')
#     p = Path(file_name)
#     if p.exists():
#         os.remove(p) #OS is removing path of that file completely from the system.
#         print("FILE DELETED")
#     else:
#         print('FILE DOES NOT EXISTS!!')

# def rename_file():
#     readfileandfolder()
#     file_name = input('Enter name of your file:')
#     p = Path(file_name)
#     if p.exists():
#         new_file = input('Enter new name of your file:')
#         p.rename(new_file)
#         print('FILE RENAME!')
#     else:
#         print('FILE NOT FOUND!')

# def create_folder():
#     readfileandfolder()
#     folder_name =input('Enter name of your folder:')
#     p = Path(folder_name)
#     if p.exists():
#         print('FOLDER ALREADY EXISTS!')
#     else:
#         p.mkdir(folder_name)
#         print('FOLDER CREATED!')

# def delete_folder():
#     readfileandfolder()
#     folder_name =input('Enter name of your folder:')
#     p = Path(folder_name)
#     if p.exists():
#         p.rmdir()
#         print('FOLDER DELETED!')
#     else:
        
#         print('FOLDER NOT FOUND!')

# def creat_file_in_folder():
#     readfileandfolder()
#     folder_name = input('Enter name of your folder:')
#     file_name = input('Enter name of your file:')
#     p = Path(folder_name/file_name)
#     if p.exists():
#         print('FILE ALREADY EXISTS!')
#     else:
#         pass








# while True:
#     print("Press 1 for creating a file")
#     print("Press 2 for reading a file")
#     print("Press 3 for updating a file")
#     print("Press 4 for deleting a file")
#     print("Press 5 for renaiming a file")
#     print("press 6 for creating a folder")
#     print("press 7 for deleting a folder")
#     print("Press 0 for exiting....")



#     option = int(input("Enter your choice: "))
#     if option ==1:
#         create_file()

#     if option ==2:
#         read_file()

#     if option == 3:
#         update_file()

#     if option == 4:
#         delete_file()
    
#     if option == 5:
#         rename_file()

#     if option == 6:
#         create_folder()

#     if option == 7:
#         delete_folder()


#     if option == 0:
#         break




from pathlib import Path
import os
import shutil


# SHOW FILES AND FOLDERS
def readfileandfolder():
    try:
        p = Path('.')
        items = list(p.rglob('*'))

        if not items:
            print("NO FILES OR FOLDERS FOUND")
            return []

        for index, file in enumerate(items):
            print(f'{index + 1} - {file}')

        return items

    except Exception as e:
        print(e)
        return []


# CREATE FILE
def create_file():
    try:
        file_name = input('Enter file name: ')

        p = Path(file_name)

        if p.exists():
            print('FILE ALREADY EXISTS!')

        else:
            with open(file_name, 'w') as file:
                content = input('Enter file content: ')
                file.write(content)

            print('FILE CREATED SUCCESSFULLY!')

    except Exception as e:
        print(e)


# READ FILE
def read_file():
    try:
        items = readfileandfolder()

        choice = int(input('Enter file number: '))

        file_path = items[choice - 1]

        if file_path.is_file():

            with open(file_path, 'r') as file:
                print("\nFILE CONTENT:\n")
                print(file.read())

        else:
            print('SELECTED ITEM IS NOT A FILE!')

    except Exception as e:
        print(e)


# UPDATE FILE
def update_file():
    try:
        items = readfileandfolder()

        choice = int(input('Enter file number: '))

        file_path = items[choice - 1]

        if file_path.exists() and file_path.is_file():

            print("1. Overwrite Content")
            print("2. Append Content")

            option = int(input('Enter your choice: '))

            if option == 1:

                with open(file_path, 'w') as file:
                    content = input('Enter new content: ')
                    file.write(content)

                print('FILE UPDATED SUCCESSFULLY!')

            elif option == 2:

                with open(file_path, 'a') as file:
                    content = input('Enter content: ')
                    file.write(content)

                print('CONTENT APPENDED SUCCESSFULLY!')

            else:
                print('INVALID OPTION')

        else:
            print('FILE NOT FOUND!')

    except Exception as e:
        print(e)


# DELETE FILE
def delete_file():
    try:
        items = readfileandfolder()

        choice = int(input('Enter file number: '))

        file_path = items[choice - 1]

        if file_path.exists() and file_path.is_file():

            file_path.unlink()

            print('FILE DELETED SUCCESSFULLY!')

        else:
            print('SELECTED ITEM IS NOT A FILE!')

    except Exception as e:
        print(e)


# RENAME FILE
def rename_file():
    try:
        items = readfileandfolder()

        choice = int(input('Enter file number: '))

        file_path = items[choice - 1]

        if file_path.exists():

            new_name = input('Enter new file name: ')

            new_path = file_path.parent / new_name

            file_path.rename(new_path)

            print('FILE RENAMED SUCCESSFULLY!')

        else:
            print('FILE NOT FOUND!')

    except Exception as e:
        print(e)


# CREATE FOLDER
def create_folder():
    try:
        folder_name = input('Enter folder name: ')

        p = Path(folder_name)

        if p.exists():
            print('FOLDER ALREADY EXISTS!')

        else:
            p.mkdir()

            print('FOLDER CREATED SUCCESSFULLY!')

    except Exception as e:
        print(e)


# DELETE FOLDER
def delete_folder():
    try:
        items = readfileandfolder()

        choice = int(input('Enter folder number: '))

        folder_path = items[choice - 1]

        if folder_path.exists() and folder_path.is_dir():

            shutil.rmtree(folder_path)

            print('FOLDER DELETED SUCCESSFULLY!')

        else:
            print('SELECTED ITEM IS NOT A FOLDER!')

    except Exception as e:
        print(e)


# CREATE FILE INSIDE FOLDER
def create_file_in_folder():
    try:
        items = readfileandfolder()

        choice = int(input('Enter folder number: '))

        folder_path = items[choice - 1]

        if folder_path.exists() and folder_path.is_dir():

            file_name = input('Enter file name: ')

            file_path = folder_path / file_name

            if file_path.exists():
                print('FILE ALREADY EXISTS!')

            else:
                with open(file_path, 'w') as file:
                    content = input('Enter file content: ')
                    file.write(content)

                print('FILE CREATED INSIDE FOLDER!')

        else:
            print('SELECTED ITEM IS NOT A FOLDER!')

    except Exception as e:
        print(e)


# MAIN MENU
while True:

    print("\n====== CRUD FILE HANDLING SYSTEM ======")

    print("1. Create File")
    print("2. Read File")
    print("3. Update File")
    print("4. Delete File")
    print("5. Rename File")
    print("6. Create Folder")
    print("7. Delete Folder")
    print("8. Create File Inside Folder")
    print("0. Exit")

    try:
        option = int(input("Enter your choice: "))

        if option == 1:
            create_file()

        elif option == 2:
            read_file()

        elif option == 3:
            update_file()

        elif option == 4:
            delete_file()

        elif option == 5:
            rename_file()

        elif option == 6:
            create_folder()

        elif option == 7:
            delete_folder()

        elif option == 8:
            create_file_in_folder()

        elif option == 0:
            print("PROGRAM EXITED")
            break

        else:
            print("INVALID CHOICE!")

    except ValueError:
        print("PLEASE ENTER A VALID NUMBER") 
        