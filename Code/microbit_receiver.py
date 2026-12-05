from microbit import *

uart.init(baudrate=115200, bits=8, parity=None,
          stop=1, tx=pin1, rx=pin2)

buffer = b""
last_received = running_time()

display.clear()

while True:
    if uart.any():
        data = uart.read()
        if data:
            buffer += data

            while b"#" in buffer:
                packet, buffer = buffer.split(b"#", 1)

                if packet.startswith(b"$08Y"):
                    try:
                        face_id = int(packet[4:6])
                        number = face_id + 1

                        if 1 <= number <= 3:
                            display.show(str(number))
                            last_received = running_time()
                    except ValueError:
                        pass
                else:
                    display.clear()

            if len(buffer) > 64:
                buffer = b""

    if running_time() - last_received > 1500:
        display.clear()

    sleep(5)