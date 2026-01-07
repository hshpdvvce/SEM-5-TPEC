def find_captains_room(k, room_list):
    room_set = set()
    unique_rooms = set()
    
    for room in room_list:
        if room in room_set:
            unique_rooms.discard(room)
        else:
            room_set.add(room)
            unique_rooms.add(room)
    
    return unique_rooms.pop()

k = int(input())
room_list = list(map(int, input().split()))
    
print(find_captains_room(k, room_list))