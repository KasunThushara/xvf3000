from tuning import Tuning
import usb.core
import usb.util
import time

# Find the USB device
dev = usb.core.find(idVendor=0x2886, idProduct=0x0018)

if dev:
    Mic_tuning = Tuning(dev)
    print(Mic_tuning.is_voice())  # Python 3 print syntax

    while True:
        try:
            print(Mic_tuning.is_voice())  # Python 3 print syntax
            time.sleep(1)
        except KeyboardInterrupt:
            break
