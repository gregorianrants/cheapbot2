from time import ticks_ms,ticks_add,ticks_diff

class Interval():
    def __init__(self,interval_ms):
        self.start_ms = ticks_ms()
        self.interval_ms = interval_ms
        
    def has_elapsed(self):
        deadline = ticks_add(self.start_ms ,self.interval_ms)
        result = ticks_diff(ticks_ms(), deadline) > 0
        if result:
            self.start_ms = ticks_ms()
            return result
        return False
    
# interval =Interval(1000)

# while True:
#     if(interval.has_elapsed()):
#         print('asdfasdfasdf')