import gpio
import time
import ui

# เตรียมหน้าจอ Playground
ui.clear()
ui.Label("ส่งข้อมูลตัวอักษร 'N' ผ่าน LED", x=190, y=70, color=0xFFFFFF, value=28)
status = ui.Label("เตรียมส่งข้อมูล...", x=190, y=150, color=0x00FF88, value=24)
hint = ui.Label("100ms ต่อ 1 Bit | บิตข้อมูล: 01001110", x=190, y=210, color=0xAAAAAA, value=20)

led = gpio.led(1)  # ใช้ LED2 (เขียว)

# บิตข้อมูลของอักษร 'N' (01001110)
bits_N = [0, 1, 0, 0, 1, 1, 1, 0]

while True:
    #1. สัญญาณเตือนเริ่มส่ง (Start Signal)
    status.text("เตรียมตัว! [Start Signal]")
    led.on()
    time.sleep_ms(1000)  # ติดค้าง 1 วินาที ให้เพื่อนรู้ว่ากำลังจะเริ่ม
    led.off()
    time.sleep_ms(300)   # เว้นจังหวะสั้นๆ ก่อนเข้าข้อมูลจริง

    #2. ส่งบิตข้อมูล 01001110 (100ms ต่อบิต)
    status.text("กำลังส่งบิตข้อมูล 'N'...")
    for bit in bits_N:
        if bit == 1:
            led.on()
        else:
            led.off()
        time.sleep_ms(100)  # แต่ละบิตกินเวลา 100 ms

    #3. จบการส่งและพักคั่นรอบ (Stop & Pause)
    led.off()
    status.text("ส่งครบแล้ว [พักคั่นรอบ]")
    time.sleep_ms(1500)     # ดับยาว 1.5 วินาที ก่อนเริ่มรอบใหม่