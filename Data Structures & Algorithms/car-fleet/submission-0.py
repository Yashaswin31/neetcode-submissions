class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse = True)
        stack = []
        for posn, spd in cars:
            time = (target - posn) / spd
            if stack and time <= stack[-1]:
                continue
            else:
                stack.append(time)
        return len(stack)