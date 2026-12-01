from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Метод {func.__name__} було викликано!")
        result = func(*args, **kwargs )
        print(f"Результат: ", result)
        return result
    return wrapper

class MethodDecoratorizer(type):
    def __new__(mcs,name,bases,attrs):
        for i,j in attrs.items():
            if (i.startswith("log_") == True and callable(j) == True) :
                attrs[i] = log_call(j)
        return super().__new__(mcs,name,bases,attrs)

class Logger(metaclass=MethodDecoratorizer):
    def log_message(self,message):
        print(message)

class FileLogger(Logger):
    def __init__ (self,filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = open(self.filename,"a",encoding="utf-8")
        return self

    def __exit__(self, exc_type, exc, tb):
        if (self.file is None):
            print("File is None")
        elif (self.file is not None):
            self.file.close()

    def log_message(self,message):
        if (self.file is not None):
            self.file.write(message + "\n")

if __name__ == "__main__":
    logger = Logger()
    logger.log_message("Main text of logger")

    with FileLogger("test_logs.txt") as file_logger:
        file_logger.log_message("First write")
        file_logger.log_message("Second write")

    print("File was closed:", file_logger.file.closed)



