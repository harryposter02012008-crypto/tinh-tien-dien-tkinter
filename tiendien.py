import tkinter as tk
from tkinter import messagebox
import ctypes

# Tắt khung gõ tạm tiếng Việt của Windows trước khi tạo cửa sổ
try:
    imm32 = ctypes.windll.imm32
    imm32.ImmDisableIME.argtypes = [ctypes.c_uint32]
    imm32.ImmDisableIME(0xFFFFFFFF)
except Exception:
    pass

cua_so_kq = None

def ve_hinh_minh_hoa(cv, mau_nen):
    """Vẽ nền trời, mây, 1 tuabin gió, 1 cột điện cao thế và ngọn đồi"""
    cv.create_oval(50, 16, 310, 130, fill="#e3f1fc", outline="")
    for x1, y1, x2, y2 in [(68, 30, 94, 41), (80, 24, 108, 39), (256, 23, 282, 34), (268, 17, 296, 32)]:
        cv.create_oval(x1, y1, x2, y2, fill="white", outline="")

    # 1. Tuabin gió (bên trái): thân tháp, 3 cánh quạt và tâm trục
    for toa_do in [(125, 42, 131, 42, 134, 96, 122, 96), (128, 42, 124, 25, 128, 10, 132, 25),
                   (128, 42, 144, 47, 156, 58, 140, 53), (128, 42, 116, 53, 100, 58, 112, 47)]:
        cv.create_polygon(toa_do, fill="white", outline="#3b4d5e", width=1.5)
    cv.create_oval(123, 37, 133, 47, fill="white", outline="#3b4d5e", width=1.5)

    # 2. Cột điện cao thế (bên phải): khung chữ A, thanh giằng chữ X và 2 tầng xà
    cac_thanh_thep = [
        (236, 20, 220, 96, 2), (236, 20, 252, 96, 2),                               # 2 chân trụ
        (233, 36, 239, 36, 1.5), (229, 54, 243, 54, 1.5), (225, 74, 247, 74, 1.5),  # Giằng ngang
        (233, 36, 243, 54, 1.2), (239, 36, 229, 54, 1.2),                           # Chữ X tầng 1
        (229, 54, 247, 74, 1.2), (243, 54, 225, 74, 1.2),                           # Chữ X tầng 2
        (225, 74, 252, 96, 1.2), (247, 74, 220, 96, 1.2),                           # Chữ X tầng 3
        (214, 36, 258, 36, 2), (214, 36, 234, 29, 1.3), (258, 36, 238, 29, 1.3),    # Xà trên
        (208, 54, 264, 54, 2), (208, 54, 231, 46, 1.3), (264, 54, 241, 46, 1.3),    # Xà dưới
    ]
    for x1, y1, x2, y2, w in cac_thanh_thep:
        cv.create_line(x1, y1, x2, y2, fill="#3b4d5e", width=w)
    for x, y in [(214, 36), (258, 36), (208, 54), (264, 54)]:                       # 4 cục sứ treo
        cv.create_line(x, y, x, y + 6, fill="#1a5fb4", width=2)

    # 3. Ngọn đồi xanh hai lớp và đường chân đế
    cv.create_oval(140, 84, 315, 132, fill="#72b85c", outline="#4a6b53", width=1.2)
    cv.create_oval(45, 86, 235, 134, fill="#8cd175", outline="#4a6b53", width=1.2)
    cv.create_rectangle(0, 104, 360, 120, fill=mau_nen, outline="")
    cv.create_line(45, 104, 315, 104, fill="#4a6b53", width=1.5)

def chon_che_do():
    """Ẩn hoặc hiện 2 mức giá phòng trọ"""
    if loai_gia.get() == "phong_tro":
        khung_gia_tro.pack(pady=5)
    else:
        khung_gia_tro.pack_forget()

def tinh_tien_sinh_hoat(so_dien):
    """Tính tiền điện sinh hoạt 5 bậc + 8% thuế VAT"""
    if so_dien <= 100:
        tien = so_dien * 1901
    elif so_dien <= 200:
        tien = 100 * 1901 + (so_dien - 100) * 2256
    elif so_dien <= 400:
        tien = 100 * 1901 + 100 * 2256 + (so_dien - 200) * 2834
    elif so_dien <= 700:
        tien = 100 * 1901 + 100 * 2256 + 200 * 2834 + (so_dien - 400) * 3440
    else:
        tien = 100 * 1901 + 100 * 2256 + 200 * 2834 + 300 * 3440 + (so_dien - 700) * 3844
    return round(tien * 1.08)

def nut_ok():
    """Đóng thông báo và reset toàn bộ về mặc định"""
    cua_so_kq.destroy()
    loai_gia.set("sinh_hoat")
    gia_tro.set(3500)
    chon_che_do()
    o_chi_so_cu.delete(0, tk.END)
    o_chi_so_moi.delete(0, tk.END)
    o_chi_so_cu.focus()

def hien_thong_bao(so_dien, tong_tien):
    """Tạo cửa sổ thông báo kết quả nằm chính giữa giao diện chính"""
    global cua_so_kq
    cua_so_kq = tk.Toplevel(cua_so_chinh)
    cua_so_kq.title("Kết quả")
    cua_so_kq.resizable(False, False)
    cua_so_kq.transient(cua_so_chinh)
    cua_so_kq.grab_set()

    cua_so_chinh.update_idletasks()
    x = cua_so_chinh.winfo_x() + (cua_so_chinh.winfo_width() - 330) // 2
    y = cua_so_chinh.winfo_y() + (cua_so_chinh.winfo_height() - 170) // 2
    cua_so_kq.geometry(f"330x170+{x}+{y}")

    noi_dung = f"Tháng này bạn đã dùng: {so_dien:,} số điện\n\nSố tiền: {tong_tien:,} VNĐ"
    tk.Label(cua_so_kq, text=noi_dung, font=("Arial", 11, "bold")).pack(pady=20)

    khung_nut = tk.Frame(cua_so_kq)
    khung_nut.pack()
    tk.Button(khung_nut, text="OK", width=10, bg="#2ec27e", fg="white", font=("Arial", 10, "bold"), command=nut_ok).pack(side="left", padx=10)
    tk.Button(khung_nut, text="Tính lại", width=10, font=("Arial", 10), command=cua_so_kq.destroy).pack(side="left", padx=10)
    cua_so_kq.focus_set()

def bam_enter(event=None):
    """Kiểm tra dữ liệu và thực hiện tính tiền"""
    if event is not None and cua_so_chinh.focus_get() == o_chi_so_cu and o_chi_so_moi.get().strip() == "":
        o_chi_so_moi.focus()
        return

    try:
        cu = int(o_chi_so_cu.get().strip())
        moi = int(o_chi_so_moi.get().strip())
    except ValueError:
        messagebox.showerror("Lỗi", "Vui lòng nhập số nguyên hợp lệ!")
        return

    if cu < 0 or moi < cu:
        messagebox.showerror("Lỗi", "Chỉ số mới phải lớn hơn hoặc bằng chỉ số cũ!")
        return

    so_dien = moi - cu
    if loai_gia.get() == "sinh_hoat":
        tong_tien = tinh_tien_sinh_hoat(so_dien)
    else:
        tong_tien = so_dien * gia_tro.get()
    hien_thong_bao(so_dien, tong_tien)

# ================= GIAO DIỆN CHÍNH =================
cua_so_chinh = tk.Tk()
cua_so_chinh.title("Tính Tiền Điện")
cua_so_chinh.resizable(False, False)
cua_so_chinh.configure(padx=20, pady=15)

x_mh = (cua_so_chinh.winfo_screenwidth() - 410) // 2
y_mh = (cua_so_chinh.winfo_screenheight() - 460) // 2
cua_so_chinh.geometry(f"410x460+{x_mh}+{y_mh}")

# 1. Khung vẽ minh họa và tiêu đề
mau_nen_chinh = cua_so_chinh.cget("bg")
khung_anh = tk.Canvas(cua_so_chinh, width=360, height=112, bg=mau_nen_chinh, highlightthickness=0)
khung_anh.pack(pady=(0, 5))
ve_hinh_minh_hoa(khung_anh, mau_nen_chinh)
tk.Label(cua_so_chinh, text="MÁY TÍNH TIỀN ĐIỆN", font=("Arial", 14, "bold"), fg="#1a5fb4").pack(pady=(0, 10))

# 2. Khung chọn biểu giá
loai_gia = tk.StringVar(value="sinh_hoat")
gia_tro = tk.IntVar(value=3500)
khung_chon = tk.LabelFrame(cua_so_chinh, text="Chọn loại giá điện", labelanchor="n", font=("Arial", 10, "bold"), padx=10, pady=8)
khung_chon.pack(fill="x", pady=(0, 10))

hang_che_do = tk.Frame(khung_chon)
hang_che_do.pack()
tk.Radiobutton(hang_che_do, text="Giá sinh hoạt", variable=loai_gia, value="sinh_hoat", font=("Arial", 10), command=chon_che_do).pack(side="left", padx=10)
tk.Radiobutton(hang_che_do, text="Giá phòng trọ", variable=loai_gia, value="phong_tro", font=("Arial", 10), command=chon_che_do).pack(side="left", padx=10)

khung_gia_tro = tk.Frame(khung_chon)
tk.Radiobutton(khung_gia_tro, text="3.500 VNĐ", variable=gia_tro, value=3500, font=("Arial", 10), fg="#c64600").pack(side="left", padx=12)
tk.Radiobutton(khung_gia_tro, text="4.000 VNĐ", variable=gia_tro, value=4000, font=("Arial", 10), fg="#c64600").pack(side="left", padx=12)

# 3. Khung nhập chỉ số và nút Enter
khung_nhap = tk.Frame(cua_so_chinh)
khung_nhap.pack(pady=8)
tk.Label(khung_nhap, text="Chỉ số cũ:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=6)
o_chi_so_cu = tk.Entry(khung_nhap, font=("Arial", 11), width=18)
o_chi_so_cu.grid(row=0, column=1, padx=10, pady=6)
o_chi_so_cu.focus()
tk.Label(khung_nhap, text="Chỉ số mới:", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=6)
o_chi_so_moi = tk.Entry(khung_nhap, font=("Arial", 11), width=18)
o_chi_so_moi.grid(row=1, column=1, padx=10, pady=6)

tk.Button(cua_so_chinh, text="Enter", font=("Arial", 11, "bold"), bg="#1a5fb4", fg="white", width=15, command=bam_enter).pack(pady=10)
cua_so_chinh.bind("<Return>", bam_enter)
cua_so_chinh.mainloop()