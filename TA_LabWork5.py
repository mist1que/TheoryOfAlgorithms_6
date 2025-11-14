# Task 1

def find_negative_indices(numbers):

    try:
        if not isinstance(numbers, list):
            raise TypeError("Вхідні дані повинні бути списком.")

        for el in numbers:
            if not isinstance(el, (int, float)):
                raise ValueError("Список повинен містити лише числа.")

        # Варіант через цикл
        result = []
        for index, value in enumerate(numbers):
            if value < 0:
                result.append(index)

        # Варіант через comprehension
        comprehension_result = [
            index for index, value in enumerate(numbers) if value < 0
        ]

        return comprehension_result

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")
        return []


# result = find_negative_indices([4, -1, 7, -5, 0, 3])
# print(result)

# Task 2

def flatten_list(data):

    try:
        if not isinstance(data, list):
            raise TypeError("Вхідні дані повинні бути списком.")

        result = []

        for element in data:
            if isinstance(element, list):
                result.extend(flatten_list(element))  # рекурсія
            elif isinstance(element, (int, float)):
                result.append(element)
            else:
                raise ValueError("Список може містити лише числа або підсписки.")

        return result

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")

# result = flatten_list([1, [2, [3, 4], 5], 6])
# print(result)

# Task 3

class CustomStopIterator:
    def __init__(self, data):
        if not hasattr(data, "__iter__"):
            raise TypeError("Об'єкт не є ітерованим.")
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        element = self.data[self.index]
        self.index += 1

        if element == "STOP":
            raise StopIteration

        return element
    
# it = CustomStopIterator(["hello", 123, "test", "STOP", "ignored"])
# for item in it:
#     print(item)


# it = CustomStopIterator(["START", "GO", "STOP", "END"])
# for item in it:
#     print(item)

# it = CustomStopIterator(["A", "B", "C", "STOP", "D", "E"])
# for t in it:
#     print(t)


# Task 4

def even_number_generator(start, end):
    try:
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("Початок і кінець діапазону повинні бути цілими числами.")
        if start > end:
            raise ValueError("Початкове значення має бути меншим або рівним кінцевому.")

        for number in range(start, end + 1):
            if number % 2 == 0:
                yield number

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")

        return

# for num in even_number_generator(5, 25):
#     print(num)

# for num in even_number_generator(0, 7):
#     print(num)

# for num in even_number_generator(12, 18):
#     print(num)
