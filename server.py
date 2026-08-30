import subprocess
import sys
import os

TOOL = "صيد لودو مدفوعه مفعله مجانيه مؤقته.py"
process = None


def start_tool():
    global process

    if process is not None and process.poll() is None:
        print("الأداة شغالة بالفعل.")
        return

    process = subprocess.Popen(
        [sys.executable, TOOL],
        cwd=os.path.dirname(os.path.abspath(__file__))
    )
    print("تم تشغيل الأداة.")


def stop_tool():
    global process

    if process is None or process.poll() is not None:
        print("الأداة متوقفة.")
        return

    process.terminate()
    process.wait()
    process = None
    print("تم إيقاف الأداة.")


while True:
    print("\n1 - تشغيل الأداة")
    print("2 - إيقاف الأداة")
    print("3 - خروج")

    choice = input("اختار: ")

    if choice == "1":
        start_tool()
    elif choice == "2":
        stop_tool()
    elif choice == "3":
        stop_tool()
        break
    else:
        print("اختيار غير صحيح.")
