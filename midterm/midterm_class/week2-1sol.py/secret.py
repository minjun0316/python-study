class SecretDairy:
    def __init__(self, dairy, page):
        self.__dairy = dairy
        self.page = page
        self.__pos = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.__pos >= len(self.__dairy):
            raise StopIteration
        res = self.__dairy[self.__pos]
        self.__pos += 1
        return res
    
