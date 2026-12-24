# VCF125 Lab · P3.1

**One USB-powered, sensorless bench prototype.** You can run the simulated recipe without opening the Breville Mini Barista. The controller cannot drive the pump yet. The repository name says VCF135, but the project targets VCF125.

[Implementation handoff](HANDOFF.md) · [Shopping list](parts.csv) · [Earlier and advanced designs](https://github.com/Yassfive20/VCF135-Lab-/tree/archive-advanced)

## 1 · Identify the parts

For software testing alone, use the [Joy-IT ESP32 USB-C](https://www.gotronic.fr/art-module-nodemcu-esp32-usb-c-47499.htm) with fitted pins and a USB data cable. The [terminal base](https://www.gotronic.fr/art-platine-bornier-esp32-50088.htm) is optional until external signals are needed. Recorded prices before shipping are €14.30 for the board and €7.80 for the base. Recheck before ordering. No sensor, scale, converter, plumbing, dimmer or custom PCB purchase for this stage.

![Top view with antenna at the top and USB-C at the bottom beside the terminal base](guide/1.svg)

## 2 · Fit the optional base with USB unplugged

Place the base flat with the Joy-IT logo toward you. Hold the board by its edges with the silver shield facing up and USB-C toward you. Look under both edges. Each of the 15 pins on each side must line up with a black socket opening. The base offers two widths. Use the rows matching the board without spreading the pins. Check both ends for an offset before pressing gently over the rows. Stop if tilted or resistant. Leave all green terminals empty.

![End view showing pins entering sockets and headers sitting flush](guide/seat.svg)

## 3 · Connect one cable

Insert the small rounded end into the ESP32. Insert the large rectangular end into the computer. The same cable supplies power and transfers firmware. A wall charger alone cannot upload code. No connection to the espresso machine is needed.

![USB-C at ESP32 and USB-A at computer](guide/2.svg)

## 4 · Run the simulator

The sketch is source code and needs a first upload. Hardware verification is pending. With the Arduino ESP32 core installed, open [lab.ino](firmware/lab/lab.ino), select the matching ESP32 board and serial port, then upload. Open Serial Monitor at 115200 baud and reset the board. Join VCF125-Bench with the printed password and open the printed IP address over HTTP. Send a question mark to print the password again.

Save three stages. Send **b** over serial to simulate brew and **x** to release. A timing fault requires release before retrying. The default 21-second recipe requests 690 cycles at nominal 50 Hz (60 + 480 + 150). Reboot clears edits. Percentages describe requested cycles. Actual pressure, strokes and cup weight remain unknown.

## 5 · Stop here

![Right header pin locations for later engineering review only](guide/3.svg)

These labels identify the ESP32 pins only. The drawing does not assign numbered base terminals. Nothing plugs into these pins yet. The machine retains its original pump power. A qualified appliance engineer must identify and validate the isolated interface before a machine cable can be drawn or installed. Do not copy the BES870 wiring.

Drawings are simplified orientation guides based on the [Joy-IT pin diagram](https://joy-it.net/files/files/Produkte/SBC-NodeMCU-ESP32-C/SBC-NodeMCU-ESP32-C_Manual-EN_2025-01-17.pdf) and [base data sheet](https://www.joy-it.net/files/files/Produkte/SBC-ESP-BO1/SBC-ESP-BO1_Datasheet-EN_2026-07-20.pdf). Check your actual revision before fitting.
