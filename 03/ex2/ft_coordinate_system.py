import math


def get_user_input() -> tuple:
    is_valid_input = False
    while is_valid_input is False:
        try:
            user_x, user_y, user_z = input("").split(",")
            return (float(user_x), float(user_y), float(user_z))
        except ValueError as error:
            print(f"Error on parameter 'XXX': {error}")
            print("Enter new coordinates as floats in format"
                  "'x,y,z': ", end="")
    return (0, 0, 0)


def get_player_pos() -> tuple:
    print("Enter new coordinates as floats in format 'x,y,z': ", end="")
    input_pos = get_user_input()
    return input_pos


def display_tuple(pos: tuple, index: int) -> None:
    if index == 1:
        print(f"Got a first tuple: {pos}")
        print(f"It includes: X={pos[0]}, Y={pos[1]}, Z={pos[2]}")
        return
    elif index == 2:
        print(f"Got a second tuple: {pos}")
        print(f"It includes: X={pos[0]}, Y={pos[1]}, Z={pos[2]}")
        return


def calculate_distance(A: tuple, B: tuple | None) -> None:
    if B is None:
        dis = math.sqrt((A[0]-0)**2 + (A[1]-0)**2 + (A[2]-0)**2)
        print(f"Distance to center: {round(dis, 4)}\n")
        return
    else:
        dis = math.sqrt((A[0]-B[0])**2 + (A[1]-B[1])**2 + (A[2]-B[2])**2)
        print(f"Distance between the 2 sets of coordinates: {round(dis, 4)}")
        return


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    posA = get_player_pos()
    display_tuple(posA, 1)
    calculate_distance(posA, None)
    posB = get_player_pos()
    display_tuple(posB, 2)
    calculate_distance(posA, posB)


if __name__ == "__main__":
    main()
