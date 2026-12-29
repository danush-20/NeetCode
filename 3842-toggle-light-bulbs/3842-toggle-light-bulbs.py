class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        status = {}
        for i in bulbs:
            if status.get(i, "off") == "off":
                status[i] = "on"
            else:
                status[i] = "off"
        return sorted([bulb for bulb, state in status.items() if state == "on"])
