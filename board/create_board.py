from random import randint




def make_board () -> list[list]:

    user_choice_size_of_length = int (input("please choice the length of the board: "))
    user_choice_size_of_width = int (input("please choice the width of the board: "))

    while (user_choice_size_of_width * user_choice_size_of_length) % 2 != 0 or user_choice_size_of_width != user_choice_size_of_length:

        print("please enter a good size, something that can be couple")
        user_choice_size_of_length = int(input("please choice the length of the board: "))
        user_choice_size_of_width = int(input("please choice the width of the board: "))

    matrix = []
    for vector in range(user_choice_size_of_length):

        vector = []

        for number in range(user_choice_size_of_width):

            vector.append(number)

        matrix.append(vector)

    return matrix


def create_couple(matrix : list[list]) -> list[list]:

    new_matrix = []

    for vector in range (len (matrix)):

        vector = []

        for number in range (len (matrix)):

            if number % 2 == 0:
                random_number = randint(0, 100)
                if random_number not in new_matrix:
                    vector.append(random_number)
                    vector.append(random_number)

        new_matrix.append(vector)

    return new_matrix


def mixing (matrix : list[list]) -> list[list]:

    list_of_all_numbers = []
    for vector in matrix:
        for number in vector:
            list_of_all_numbers.append(number)

    for number in range(1000):
        index_1 = randint(0, len(list_of_all_numbers) - 1)
        index_2 = randint(0, len(list_of_all_numbers) - 1)
        temp_index = list_of_all_numbers[index_2]
        list_of_all_numbers[index_2] = list_of_all_numbers[index_1]
        list_of_all_numbers[index_1] = temp_index

    mixed_matrix = []
    counter = 0

    for vector in range (len (matrix)):

        vector = []

        for number in range (len (matrix)):

            vector.append(list_of_all_numbers[counter])
            counter += 1

        mixed_matrix.append(vector)

    return mixed_matrix


def turn_over_the_card (matrix : list[list]) -> list[list]:

    turn_over_matrix = []

    for vector in range (len (matrix)):

        vector = []

        for number in range (len (matrix)):

            vector.append("x")

        turn_over_matrix.append(vector)

    return turn_over_matrix