class FakeDatabase:
    def get_data(self):
        print("Pobieram dane z bazy...")
        return ["Pies", "Kot", "Małpa"]

class Pelnomocnik:
    def __init__(self):
        self._database = FakeDatabase()
        self._cache = None
    def get_data(self):
        if self._cache is None:
            print("Pelnomocnik pobiera dane z bazy")
            self._cache = self._database.get_data()
        else:
            print("Zwracam z cache")
        return self._cache

def client(service):
    data = service.get_data()
    print("Dane:", data)

service = Pelnomocnik()
client(service)
client(service)