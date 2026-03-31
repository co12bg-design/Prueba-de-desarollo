import json
import os

DATA_JSON = os.path.join('data', 'data.json')

def register_student_json(diccionary):
    register = read_student_json()
    register.append(diccionary)
    with open(DATA_JSON, 'w', encoding='utf-8') as f:
        json.dump(register_student_json, f, ensure_ascii=False, indent=2)

def read_student_json():
    if not os.path.isfile(DATA_JSON):
        return []
    with open(DATA_JSON, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def update_student_json(id_valor, campo_id, new_data):
    register = read_student_json()
    update = False
    for reg in register:
        if reg[campo_id] == id_valor:
            reg.update(new_data)
            update = True
    if update:
        with open(DATA_JSON, 'w', encoding='utf-8') as f:
            json.dump(register, f, ensure_ascii=False, indent=2)
    return update

def delete_student_json(id_valor, campo_id):
    register = read_student_json()
    nuevos = [reg for reg in register if reg[campo_id] != id_valor]
    if len(nuevos) != len(register):
        with open(DATA_JSON, 'w', encoding='utf-8') as f:
            json.dump(nuevos, f, ensure_ascii=False, indent=2)
        return True
    return False    

def check_student_name(name):
    register= read_student_json
    results=[]
    for reg in register: 
        if name.lower() in reg ["name"].lower():
            results.append(reg)
    return results 

def check_student_id(id_valor, campo_id="id"): 
    register = read_student_json()
    for reg in register:
        if reg[campo_id] == id_valor:
            return reg
    return None

def print_student(student):
    print(f"[{id['id']}] {student['name']} | {student['age']} years | Grade: {student['grade'].capitalize()} | Status: {student['status'].capitalize()}")

def request_value ():
    
        id=int(input("add id:"))
        name=str(input("add name:"))
        age=int(input("add age:"))
        grade= input ("add grade:")
        while True:
            student_status = input("status (1. active, 2. inactive): ")
            if student_status == '1':
                status = "activo"
                break
            elif student_status == '2':
                status = "inactive"
                break
            else:
                print("invalid option, try again!")
            return{
                id:name.lower,
                age:age,
                grade:grade,
                status:status }
