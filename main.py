class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.count = 0
        return cls._instance


a = Singleton()
b = Singleton()
print("a is b :", a is b)
print("id(a) :", id(a))
print("id(b) :", id(b))

a.count += 1
print("a로 count 변경 후 b.count :", b.count)