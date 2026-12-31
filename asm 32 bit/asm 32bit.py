import os
import webbrowser as w

# موقع ويب لتجربة كود الاسمبلي
def run():
    w.open("https://vikramkangotra.com/learn/os/playground?utm_source=chatgpt.com")

def file_new_w(file):
    os.system(f"type nul > {file}")

def file_new(file):
    os.system(f"touch {file}")

def jmp(file):
    os.system(f"echo jmp $ >>{file}")

def kernal_jmp(file):
    os.system(f"echo jmp 0x1000:0x0000>>{file}")

def loop(file, loop):
    os.system(f"echo {loop}:>>{file}")

def mov(file, r, v):
    os.system(f"echo mov {r},{v}>>{file}")

def add(file, v1, v2):
    os.system(f"echo add {v1},{v2}>>{file}")

def sub(file, v1, v2):
    os.system(f"echo sub {v1},{v2}>>{file}")

def mul(file, v1, v2):
    os.system(f"echo mul {v1},{v2}>>{file}")

def div(file, v):
    os.system(f"echo div {v}>>{file}")

def idiv(file, v):
    os.system(f"echo idiv {v}>>{file}")

def imul(file, v1, v2):
    os.system(f"echo imul {v1},{v2}>>{file}")

def inc(file, v):
    os.system(f"echo inc {v}>>{file}")

def dec(file, v):
    os.system(f"echo dec {v}>>{file}")

def neg(file, v):
    os.system(f"echo neg {v}>>{file}")

def int(file, v):
    os.system(f"echo int {v}>>{file}")


# عرض البطارية
def battery_on(file):
    with open(file, "a") as f:
        f.write("""mov ax, 0x5301
xor bx, bx
int 0x15
mov ax, 0x530A
mov bx, 1
int 0x15
jc error
mov al, cl
xor ah, ah
mov bl, 10
div bl
""")

def battery_two(file, ratio):
    with open(file, "a") as f:
        f.write("""mov dl, al
mov dh, ah
mov ah, 0x0E
mov al, dl
add al, '0'
int 0x10
mov al, dh
add al, '0'
int 0x10
""")
        f.write(f"mov al, '{ratio}'\n")
        f.write("int 0x10\n")

def battery_three(file, error):
    with open(file, "a") as f:
        f.write(f"""hang:
jmp hang
error:
mov ah, 0x0E
mov al, '{error}'
int 0x10
jmp hang
""")

# Definitions

# تعريف بايت 8-bit
def db(file, name, value):
    with open(file, "a") as f:
        f.write(f"{name} db {value}\n")

# تعريف كلمة 16-bit
def dw(file, name, value):
    with open(file, "a") as f:
        f.write(f"{name} dw {value}\n")

# تعريف كلمة 32-bit
def dd(file, name, value):
    with open(file, "a") as f:
        f.write(f"{name} dd {value}\n")

# تعريف كلمة 64-bit
def dq(file, name, value):
    with open(file, "a") as f:
        f.write(f"{name} dq {value}\n")


# تعريف نص
def string(file, name, value):
    with open(file, "a") as f:
        f.write(f"{name} db '{value}', 0\n")


# تعريف مصفوفة
def array(file, name, values):
    with open(file, "a") as f:
        f.write(f"{name} db {values}\n")


# تعريف ثابت
def equ(file, name, value):
    with open(file, "a") as f:
        f.write(f"{name} equ {value}\n")


# حجز مساحة في الذاكرة
def resb(file, name, size):
    with open(file, "a") as f:
        f.write(f"{name} resb {size}\n")


def resw(file, name, size):
    with open(file, "a") as f:
        f.write(f"{name} resw {size}\n")


def resd(file, name, size):
    with open(file, "a") as f:
        f.write(f"{name} resd {size}\n")


# تعريف عنوان
def label(file, name):
    with open(file, "a") as f:
        f.write(f"{name}:\n")
# القفز إلى عنوان في الذاكرة
def jmp_(file, address):
    with open(file, "a") as f:
        f.write(f"jmp {address}\n")


# شل
def i_input(file):
    os.system(f"echo mov ah, 0>>{file}")
    os.system(f"echo int 16h>>{file}")

def i_input_char(file, char, loop):
    os.system(f"echo cmp al, '{char}'>>{file}")
    os.system(f"echo je {loop}>>{file}")

def i_input_loop(file, open, loop):
    os.system(f"echo {loop}:>>{file}")
    os.system(f"echo mov si, {open}>>{file}")


# توقف BREAK
def hlt(file):
    with open(f"{file}", "a") as f:
        f.write("hlt\n")


# إعادة التشغيل reboot
def reboot(file):
    with open(f"{file}", "a") as f:
        f.write("db 0xEA\n")
        f.write("dw 0x0000\n")
        f.write("dw 0xFFFF\n")


# طباعة نص بالكامل
def msg(file):
    os.system(f"echo mov si,msg>>{file}")

def printf_on(file, loop):
    os.system(f"echo lodsb>>{file}")

    with open(f"{file}", "a") as f:
        f.write("cmp al, 0\n")

    os.system(f"echo je {loop}>>{file}")
    os.system(f"echo mov ah, 0x0E>>{file}")
    os.system(f"echo int 0x10>>{file}")
    os.system(f"echo jmp print>>{file}")
    os.system(f"echo {loop}:>>{file}")
    os.system(f"echo mov ah, 00h>>{file}")
    os.system(f"echo int 16h>>{file}")
    os.system(f"echo cli>>{file}")
    os.system(f"echo hlt>>{file}")

def printf_two(file, text):
    with open(f"{file}", "a") as f:
        f.write(f"msg db '{text}', 0\n")


# إعدادات الاسمبلي
def bits(file, bits):
    os.system(f"echo [BITS {bits}]>>{file}")

def org(file, org):
    os.system(f"echo [ORG {org}]>>{file}")

def ah(file):
    os.system(f"echo mov ah,0x0E>>{file}")

def echo(file, char):
    with open(f"{file}", "a") as f:
        f.write(f"mov al,'{char}'\n")
    os.system(f"echo int 0x10>>{file}")

def stuffing(file, bit):
    with open(f"{file}", "a") as f:
        f.write(f"times {bit}-($-$$) db 0\n")

def Signature_Betlower(file):
    os.system(f"echo dw 0xAA55>>{file}")

def input(file, int):
    os.system(f"echo mov ah,00h>>{file}")
    os.system(f"echo int {int}>>{file}")

def input_echo(file, int):
    os.system(f"echo mov ah,0Eh>>{file}")
    os.system(f"echo int {int}>>{file}")


# start:
def start(file):
    os.system(f"echo start:>>{file}")


# print:
def printf(file):
    os.system(f"echo print:>>{file}")
