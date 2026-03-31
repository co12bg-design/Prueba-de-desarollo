#initially we takje the functions we define in the service module. 
from service import *
#this is a friendly menu wich give you the option to manag the student information and register, we dfine the fucion menu and use the option pŕtin to displey the opyions. 
def menu():
    print("\n" + "="*45)
    print(" Student managment system")
    print("1. Register student")
    print("2. Review register students")
    print("3. Search student")
    print("4. Update register")
    print("5. Delete student")
    print("6. sign out")
    print("-" * 45)
#using the while true cicle and adding that the option the client can choose are between 1-6 avoid the person choosing invalid options and it show amessage when the wrong one is enter.
while True:        
        op = input("choose an option (1-6): ")

        if op == '1':
#the first option give the person the availability to save student information, like the id, name, age, grade and if they are active or not. them it show a clear message about if the operation was or not compelted succesfully. 
            print("\n--- add student---")
            new_data = request_value() 
            register_student_json(new_data)
            print("\n=> ¡new student added sucessfully!")
#in this option the system us the json docs for validate if the student exist or not and them diplay it using  duntion we define as print_student. we can see how we use the read part of the crud method for see the informations aved in the doc. 
        elif op == '2':    
            print("\n--- view student ---")
            register = read_student_json()
            if not register:
                print("the student does not exist.")

            else:
                for r in register:
                    print_student(r)
#in this option we want to add an extra feature of the user wich allow it to search one student into all the students just enter the name or the id. 
        elif op == '3':
            print("\n--- search student ---")
            while True:
                tipo = input("check for (1) ID or (2) Name: ")
                if not tipo in ['1', '2']:
                    
                    print("Invalid option.")    
                
                if tipo == '1':
                        id_check = input ("Enter a valid id")
                result = check_student_id(id_check)
                if result:
                            print("\n the student is listed in the register")
                            print_student(result)
                else:
                            print("the id does noy exist.")
                if tipo== '2':
                    name_check = input("Enter valid name: ").strip()
                    result = check_student_name(name_check)
                    if result:
                            print ("\n the student is listed in the register.{len(resultados)} registro(s):")
                    for r in result:
                            print_student(r)
                else:
                        print("the student is not listed in the register.")
#this is one oif the basics one, just allow the user the option to update the information sabed in the json doc, using dictionarys and combination of key and value.
        elif op == '4':
            print("\n--- Update student ---")
            id_valor = request_value, input("Enter student's id: ")            
            while True:
                if check_student_id(id_valor) is not None:
                    print(f"Enter the new id: {id_valor}")
                new_data = request_value(id_added=id_valor)
                update = update_student_json(id_valor, 'id', new_data)
                if update:
                    print("\n update sucess!")
                else:
                    print(" the id is listed in the register.")
        elif op == '5':
            print("\n--- Delete student---")
            id_valor = request_value, input("add the id that you want delete: ")
            if check_student_id(id_valor) is not None:
                while True:
                    confirm = input(f"Are you sure to delete this id {id_valor}? (y/n): ").lower()
                    if confirm in ['y', 'n']:
                        break
                    
                if confirm == 'y':
                    delete = delete_student_json(id_valor, 'id')
                    if delete:
                        print("\n the student was deleted")
                    else:
                        print("\n the process was not completed.")
                else:
                    print("\n operation canceled.")
            else:
                print("the id is not listed in the register.") 
            break
        elif op == '6':
            print("\n See you!")          
        else:
            print("\n invalid option, try again with a number (1-6).")
