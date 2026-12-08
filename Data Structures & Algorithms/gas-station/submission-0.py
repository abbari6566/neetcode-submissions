class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        #first check if it is possible or not
        total_gas, total_cost = 0, 0 
        for g, c in zip(gas, cost):
            total_gas += g
            total_cost += c
        
        if total_gas < total_cost:
            return -1
        
        current_gas, start_idx = 0, 0

        for i in range(len(gas)):
            current_gas += gas[i] - cost[i]

            if current_gas < 0:
                start_idx = i + 1
                current_gas = 0
                
        return start_idx

        