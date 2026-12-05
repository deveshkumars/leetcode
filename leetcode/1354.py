class Solution:
    def isPossible(self, target: List[int]) -> bool:

        # [17, 3, 5]

        if len(target) == 1:
            if target[0] == 1:
                return True
            else:
                return False

        verbose = False
        # choose highest value
        arr = target.copy()
        arr_heap = [(-1 * x, idx) for idx, x in enumerate(arr)]
        heapq.heapify(arr_heap)
        curr_sum = sum(arr)
        while arr_heap:
            if verbose: print(arr) 
            x, idx = heapq.heappop(arr_heap)
            x *= -1
            sum_arr = curr_sum - x
            if verbose: print(f"x is {x} and idx is {idx} and sum_arr is {sum_arr}")
            if sum_arr > x:
                return False
            if sum_arr == 1:
                return True
            if sum_arr > 1:
                arr[idx] = x % sum_arr
            else:
                arr[idx] = x - sum_arr
            
            curr_sum -= (x - arr[idx])
            heapq.heappush(arr_heap, (-1 * arr[idx], idx))
            if min(arr) < 1:
                return False
            if max(arr) == 1 and min(arr) == 1:
                return True

        [9, 3, 5]
        [1, 3, 5]
        [1, 3, 1]
        [1, 1, 1]


        # n = len(target)
        # arr = [1] * n
        # arr_heap = [(x, idx) for idx, x in enumerate(target.copy())]
        # heapq.heapify(arr_heap)

        # while arr_heap:
        #     print("arr is, ", arr)
        #     print("target is", target)
        #     if sum(target) == 0:
        #         return True
        #     x = sum(arr)
        #     print("x is" , x)
        #     minval, minidx = heapq.heappop(arr_heap)
        #     print(f"minval is {minval} and minidx is {minidx}")
        #     if x > minval:
        #         return False
        #     elif minval - x > 0:
        #         heapq.heappush(arr_heap, (minval, minidx))
        #     arr[minidx] = x
        #     # target[minidx] -= x
        # return True


