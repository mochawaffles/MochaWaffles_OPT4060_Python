import time
from smbus2 import SMBus

class opt4060:
    def __init__(self):
        self.addr = 0x45
        self.ch0 = 0x00

    def read_ch0(self):
        with SMBus(1) as bus:
            resp = bus.read_byte_data(self.addr, self.ch0)
        return resp


opt = opt4060()

print(opt.read_ch0())
    
