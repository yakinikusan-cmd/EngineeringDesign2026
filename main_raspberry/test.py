from map import Map


map = Map()


while True:
    char = input("mozi")
    print(map.get_pos_by_letter(char).x)
    print(map.get_pos_by_letter(char).y)