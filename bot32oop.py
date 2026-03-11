from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    
		pass

class Phone(Field):
    
    def __init__(self, value):
        if len(value) == 10 and value.isdigit():
            super().__init__(value)
        else:
            raise ValueError("_____")
  
	

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))
        return "Phone added."

    def remove_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return "Phone removed."

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
    
  

    def edit_phone(self, old_phone, new_phone):
        for p in self.phones:
            if p.value == old_phone:
                p.value = new_phone
                return "Phone updated."
        return "Phone not found."

    

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
             return p
        return None



class AddressBook(UserDict):
    
    def add_record(self, record):
        self.data[record.name.value] = record


    def find(self, name):
        return self.data.get(name)
    
    def delete(self, name):
        if name in self.data:
            self.data.pop(name)
            return "Contact deleted."
        return "Contact not found."



def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter user name."
        except Exception as e:
            return f"An error occurred: {e}"
    return inner

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, contacts):
    name, phone = args
    record = Record(name)
    record.add_phone(phone)
    contacts.add_record(record)
    return "Contact added."

@input_error
def change_contact(args, contacts):
    name, phone = args
    
    if name in contacts:
        contacts = contacts[name]
        contacts.edit_phone(contacts.phones[0].value, phone)
        return "Phone is changed."
    else:
        return "Contact not found."
    

@input_error
def show_phone(args, contacts):
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found."
    


def show_all(args, contacts):
    result = ""
    for name, record in contacts.data.items():
        result += f"{record}\n"
    return result

def main():
    contacts = AddressBook()
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        commands = {
    "add": add_contact,
    "change": change_contact,
    "phone": show_phone,
    "all": show_all}
        if command in commands:
            print(commands[command](args, contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()



