class Utilities:
    numbers = (10, 20, 30)
    colors = {"red", "green", "blue"}
    student = {"name": "Adam", "age": 17}
    fruits = ["apple", "banana", "orange"]

    @staticmethod
    def show_data() -> None:
        for data in (Utilities.numbers,
                     Utilities.colors,
                     Utilities.student,
                     Utilities.fruits):
            print(data)


Utilities.show_data()