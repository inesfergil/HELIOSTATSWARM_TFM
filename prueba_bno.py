# Prueba mínima de las dos BNO055 (sin CAN, cámara ni actuador)
# Uso: python3 prueba_bno.py        -> bus 1 (pines 3/5)
#      python3 prueba_bno.py 3      -> bus 3 (i2c-gpio, pines 16/18)
import sys, time, adafruit_bno055

bus = int(sys.argv[1]) if len(sys.argv) > 1 else 1
if bus == 1:
    import board, busio
    i2c = busio.I2C(board.SCL, board.SDA)
else:
    from adafruit_extended_bus import ExtendedI2C
    i2c = ExtendedI2C(bus)

for addr in (0x28, 0x29):
    try:
        s = adafruit_bno055.BNO055_I2C(i2c, address=addr)
        time.sleep(0.5)
        for _ in range(5):
            print(hex(addr), s.euler)
            time.sleep(0.2)
        print(hex(addr), "OK\n")
    except Exception as e:
        print(hex(addr), "FALLA:", repr(e), "\n")
