from machine import Pin
import time
from time import ticks_ms,ticks_add,ticks_diff

class Button:
    def __init__(self,pin_num):
        self.button = Pin(pin_num,Pin.IN,Pin.PULL_DOWN)
        self.previous_state = False
        self.state = False
        self.debouncing = False
        self.initial_ms = 0
        self.latched = False
        self._has_changed = False
        
    def is_debounce_elapsed(self):
        deadline = ticks_add(self.initial_ms ,15)
        return ticks_diff(ticks_ms(), deadline) >0
    
    def value(self):
        return self.button.value()
    
    def start_debouncing(self):
        self.debouncing=  True
        self.initial_ms = ticks_ms()
        
    def has_changed(self):
        result = self._has_changed
        self._has_changed = False
        return result
        
    def debounce(self):
        if self.debouncing==False:
            if self.value() != self.state:
                self.start_debouncing()
        elif self.is_debounce_elapsed():
            if(self.value() != self.state):
                self.state = not self.state
                self._has_changed = True
            self.debouncing = False
            
    def update(self):
        self.debounce()

            
                

        
        
    
        

