import heapq
from collections import defaultdict


class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        '''
        This will be solving using an A* algorithm
        '''
        # initialize:
        ring_dict = defaultdict(list)
        [ring_dict[letter].append(ind) for ind, letter in enumerate(ring)]
        ring_pointer = 0
        ring_size = len(ring)
        key_pointer = 0
        final_key_pointer = len(key)
        explored = set()
        def min_spin(current, target) -> int:
            return min(abs((target - current) % ring_size), abs((current - target) % ring_size))



        letter = key[key_pointer]
        frontier = []
        distance_travelled = 0
        crow_flies = final_key_pointer - key_pointer
        for new_ring_pointer in ring_dict[letter]:
            spin = min_spin(current=ring_pointer, target=new_ring_pointer)
            further_distance = spin + 1 # button push
            dist_travelled = distance_travelled + further_distance
            frontier.append((dist_travelled + crow_flies, dist_travelled, key_pointer + 1, new_ring_pointer))

        heapq.heapify(frontier)
        while frontier:
            _, distance_travelled, key_pointer, ring_pointer = heapq.heappop(frontier)
            place = (key_pointer, ring_pointer)
            if place in explored: continue
            explored.add(place)
            if key_pointer == final_key_pointer: return distance_travelled
            letter = key[key_pointer]
            if letter == key[key_pointer - 1]:
                if key_pointer == final_key_pointer - 1: return distance_travelled + 1
                heapq.heappush(frontier, (_, distance_travelled + 1, key_pointer + 1, ring_pointer))
                continue
            crow_flies = final_key_pointer - key_pointer
            for new_ring_pointer in ring_dict[letter]:
                spin = min_spin(current=ring_pointer, target=new_ring_pointer)
                further_distance = spin + 1  # button push
                dist_travelled = distance_travelled + further_distance
                place = (key_pointer + 1, new_ring_pointer)
                if place in explored: continue
                heapq.heappush(frontier,(dist_travelled + crow_flies, dist_travelled, key_pointer + 1, new_ring_pointer))


if __name__ == '__main__':
    solution = Solution()
    print(solution.findRotateSteps("godding", "gd"))