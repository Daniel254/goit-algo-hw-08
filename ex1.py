import heapq


def min_cost_to_connect_cables(cables: list[int]) -> int:
    if not cables:
        return 0
    
    if len(cables) == 1:
        return 0
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        connection_cost = first + second
        total_cost += connection_cost
        
        heapq.heappush(heap, connection_cost)

    return total_cost


if __name__ == "__main__":
    cables1 = [4, 3, 2, 6]
    print(f"Кабелі: {cables1}")
    print(f"Мінімальні витрати: {min_cost_to_connect_cables(cables1)}")
