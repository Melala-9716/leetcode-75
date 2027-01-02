class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        room_key_map_list = {
            i:[] for i in range(len(rooms))
        }
        for idx, room in enumerate(rooms):
            room_key_map_list[idx].extend(room)
        visited_set = set()
        def dfs(room):
            if room in visited_set:
                return False
            visited_set.add(room)
            for room in room_key_map_list[room]:
                dfs(room)
            if len(visited_set) == len(rooms):
                return True
            return False
        return  dfs(0)
       
        
