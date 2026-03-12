from functools import wraps

class User:  
    __slots__ = ['id', 'username', 'role', 'safe']
    _roles = {'GUEST': 10, 'USER': 20, 'ADMIN': 30}
    
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role
        self.safe = ''
    
    def __str__(self):
        return f"{self.id}. {self.username}, {self.role}"
    
    def __lt__(self, other):
        return self._roles[self.role] < self._roles[other.role]
    
    def __enter__(self):
        self.safe = self.role
        self.role = "ADMIN"
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.role = self.safe
        return False

def access_level(req_role):
   def decorator(func):
       @wraps(func)
       def wrapper(user,*args,**kwargs):
          us=User(0,"a",req_role)
          if user<us:
             raise PermissionError("Access denied")
          return func(user,*args,**kwargs)
       return wrapper
   return decorator


@access_level("ADMIN")
def test_func(user):
   print("Access approved")


user=User(1,"Ann","USER")
print(user)

try:
   test_func(user)
except PermissionError:
   print("Access denied")

with user:
   print(user)
   test_func(user)
print(user)

          
      