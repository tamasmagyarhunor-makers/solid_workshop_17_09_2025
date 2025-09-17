## SOLID principles
# Single Responsibility Principe
# Open/Closed Principle
# Liskov's Substitution Principle
# Interface Seggregation Principle
# Dependency Inversion Principle

### Single Responsibility Principle
# - every entity or class belongs to one particular business stakeholder/department. eg. (customer) Account -> Partnerships .
# (not Hunors interpretation)
# - every programming entity (function/class/module) should be responsible for doing just 1 and 1 thing
# check whether a function/class/module respects SRP: ask yourself, what is its responsibility? if you have the 'and' word in
# in your answer, its probably not respecting the SRP. 

# not respecting SRP
class WriteObject():
    def __init__(self, type):
        self.type = type

class Notebook():
    def __init__(self, write_object):
        self.write_object = write_object
    
    def write(self, text):
        if self.write_object.type == "ball pen":
            self.__turn_on(self.write_object)
            return text
        elif self.write_object.type == "ink pen":
            if self.__has_enough_ink(self.write_object):
                return text
            else:
                self.__refill_ink(self.write_object)
                return text
        elif self.write_object.type == 'pencil':
            if self.__sharp_enough(self.write_object):
                return text
            else:
                self.__sharpen(self.write_object)
                return text
        else:
            raise Exception("need some write object to write")
            
    # private methods
    def __sharpen(write_object):
        # sharpen the pencil
        pass

    def __refill_ink(write_object):
        # refill ink
        pass

    def __sharp_enough(write_object):
        # check if pencil is sharp enough
        pass


    def __has_enough_ink(write_object):
        # check if ink pen it has enough ink
        pass

    def __turn_on(write_object):
        #press the top of the ball pen to turn it on
        pass

pencil = WriteObject('pencil')

notebook = Notebook(pencil)
notebook.write('hi my dear calendar')

# respecting SRP
class WriteObject(): # abtract
    def __init__(self):
        raise Exception('WriteObject cant be instantiated')
    
    def write(self, text):
        raise Exception('WriteObject cant write, please instantiate a Pencil, Ink Pen or Ball Pen')
    
class Pencil(WriteObject):
    def __init__(self):
        pass

    def write(self, text):
        if self.__sharp_enough():
            return text
        else:
            self.__sharpen()
            return text
        
    # private
    def __sharp_enough(self):
        # check if the pencil is sharp enough
        pass

    def __sharpen(self):
        # sharpen the pencil
        pass

class BallPen(WriteObject):
    def __init__(self):
        pass

    def write(self, text):
        self.__turn_on()
        return text
    
    #private
    def __turn_on():
        # turn on the ball pen
        pass


class InkPen(WriteObject):
    def __init__(self):
        pass

    def write(self, text):
        if self.__has_enough_ink():
            return text
        else:
            self.__refill_ink()
            return text
        
    #private

    def __has_enough_ink(self):
        # check if there is enough ink
        pass

    def __refill_ink(self):
        # refill the ink
        pass


# BallPen, InkPen and Pencil => WriteObject 
class Notebook():
    def __init__(self, write_object):
        self.write_object = write_object
        self.pages = []

    def write_to_pages(self, text):
        return self.pages.append(self.write_object.write(text))



### Open/Closed principle
# programming entities functions/classes/modules should be OPEN for extension, but CLOSED for modification

class Human:
    def open():
        return True

class Door:
    def open(human):
        return human.open_door()

human = Human()
door = Door()

door.open(human) #=> True 100% of the time

# violating the Open/Closed Principle
class Human:
    def __init__(self, age):
        self.age = age

    def open():
        return True

human = Human()
door = Door()

door.open(human) #=> True 100% of the time

class Human:
    def __init__(self, age):
        self.age = age

    def open():
        if self.age > 3:
            return True
        else:
            return False

human = Human()
door = Door()

door.open(human) #=> True/False from time to time

# respecting Open/Closed Principle , extending the class

class Human:
    def open():
        return True
    
    def hello():
        return "Hello!"

class Door:
    def open(human):
        return human.open_door()

class Child(Human):
    def open():
        return False
    
    def cry():
        return "Crying loud!"


human = Human()
door = Door()

door.open(human) #=> True 100% of the time


### Liskov's Substitution Principle
class Person():
    def say_hello():
        return "Hello, how are you?"
    
    def walk():
        return "walking"
    
    def eat():
        return "eating"

class App:
    def run(Person: person):
        person.say_hello()
        return "Person said Hello!"

app = App()
person = Person()
app.run(person)

class GermanPerson(Person):
    def say_hello():
        return "Hallo, Guten Tag!"
    
app = App()
person = GermanPerson()
app.run(person)

### Interface Seggregation Principle
# a programming entity (functions/classes/modules) should not have access to attributes or functionality they don't use/need
# violating the ISP
class MakersVisitor():
    def use_kitches():
        return True
    
    def use_fridge():
        return True
    
    def make_coffee():
        return True

    def check_in_a_visitor(visitor):
        return True

class MakersStudent(MakersVisitor):
    pass

class Visitor:
    pass

student = MakersStudent()
malicious_visitor = Visitor("malicious intent person")

student.check_in_a_visitor(malicious_visitor) # Hafsah upset, Makers at danger

# respecting the ISP
class MakersVisitor():
    def use_kitches():
        return True
    
    def use_fridge():
        return True
    
    def make_coffee():
        return True

    def check_in_a_visitor(visitor):
        return True

class MakersStudent(MakersVisitor):
    def check_in_a_visitor(visitor):
        return raise Exception('Students cant check visitors in, please find a Makers Employee')


### Dependency Inversion Principle 
# objects should depend on abstractions and not concretions

# violating the DIP
class Base64Hasher:
    def hash_text(text):
        return hash64(text)
    
class Base128Hasher:
    def hash_text(text):
        return hash128(text)

class Base256Hasher:
    def hash_text(text):
        return hash256(text)

class PasswordHasher:
    def __init__(self):
        self.hasher = Base256Hasher() # tightly coupled with BaseWHATEVERHasher
    
    def hash_password(self, password):
        return self.hasher.hash_text(password)

password_hasher = PasswordHasher() # instantiate with a Base256Hasher

# respeting the DIP
class Base64Hasher:
    def hash_text(text):
        return hash64(text)
    
class Base128Hasher:
    def hash_text(text):
        return hash128(text)

class Base256Hasher:
    def hash_text(text):
        return hash256(text)


class PasswordHasher:
    def __init__(self, hasher = Base256Hasher()):
        self.hasher = hasher
    
    def hash_password(self, password):
        return self.hasher.hash_text(password)

hasher = Base128Hasher()
password_hasher = PasswordHasher(hasher)

hasher = Base256Hasher()
password_hasher = PasswordHasher(hasher)