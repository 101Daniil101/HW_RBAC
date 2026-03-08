from functools import wraps

def access_level(required_role):
    def decorator(func):
        @wraps(func) # можно будет вывести название функции и докстринг 
        def wrapper(user, *args, **kwargs):  
            ranks = {'guest':1, 'intern':2, 'admin':3, 'director':4}
            if user.user_id < ranks[required_role]:
                raise PermissionError("Недостаточно прав")
            return func(user, *args, **kwargs)
        return wrapper
    return decorator

      
class User():
    __slots__ = ('user_id','username','role') # не можем добавлять новые атрибуты объекту 
    def __init__(self, user_id, username, role):
        self.user_id = user_id
        self.username = username
        self.role = role

    def __str__(self): # информация об объекте для пользователя 
        return f'Name: {self.username}. Position in the company: {self.role}'

    def __repr__(self): #  информация об объекте для разработчиков 
         return f'ID: {self.user_id}. Name: {self.username}. Position in the company: {self.role}'
    
    def __gt__(self, other): # так можно сравнивать объекты благодаря каким-либо атрибутам
        return self.user_id > other.user_id 

    @access_level("admin") 
    def change_role(self, person, new_role):
        ''' Директор или админ может повысить или понизить''' # эти комментарии - докстринг 
        if (self > person): # чтобы админ не смог изменить роль директора
            person.role = new_role 

            ranks = {'guest':1, 'intern':2, 'admin':3, 'director':4}
            person.user_id = ranks[new_role]

class Guest(User):
    def __init__(self, username):
        super().__init__(user_id=1, username=username, role='guest') # вызывает родительский класс, чтобы обращаться к его атрибутам 

class Intern(User):
    def __init__(self, username):
        super().__init__(user_id=2, username=username, role='intern')


class Admin(User):
    def __init__(self, username):
        super().__init__(user_id=3, username=username, role='admin')

class Director(User):
    def __init__(self, username):
        super().__init__(user_id=4, username=username, role='director')


class SudoMode:
    def __init__(self, user):  # получаем пользователя 
        self.user = user
        self.original_role = None
        self.original_id = None

    def __enter__(self):  # при входе в with 
        self.original_role = self.user.role 
        self.original_id = self.user.user_id  
        self.user.role = 'admin'  
        self.user.user_id = 3          
    
    def __exit__(self, exc_type, exc_val, exc_tb): # exc_type, exc_val, exc_tb про ошибки 
        self.user.role = self.original_role
        self.user.user_id = self.original_id
        

person = Intern("Sonya")
person = User(1, "Yana", "Director")

print(person.__repr__)

person_3 = Guest("Nastya")

with SudoMode(person_3):
    person_3.change_role(person, 'intern')

print (person.__repr__)
print(person_3.__repr__)


