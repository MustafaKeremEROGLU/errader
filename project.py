import tkinter as tk
from tkinter import ttk, Menu, filedialog as fd

root = tk.Tk()
root.title("Kelime Gösterici")
root.geometry("800x400")

# --- GLOBAL DEĞİŞKENLER ---
words = []
word_index = 0
kelime_gosterimi_aktif = False
hiz_ms = 500
maksimum_kelime_sayisi = 999999999999999999999999
secili_hiz_label = tk.StringVar()
secili_hiz_label.set("✓ Orta (0.5sn)")

# --- TEXT ALANI (yerine Label yerine) ---
text_display = tk.Text(root, font=("Arial", 120), height=1, borderwidth=0, highlightthickness=0)
text_display.tag_configure("center", justify="center")
text_display.tag_configure("red", foreground="red")


# --- ORTADAKİ HARFİ RENKLİ GÖSTER ---
def show_word_highlighted(word):
    text_display.delete("1.0", tk.END)
    text_display.tag_remove("red", "1.0", tk.END)

    length = len(word)
    if length == 0:
        return

    mid = (length - 1) // 2  # Tekte ortadaki, çiftte soldaki
    before = word[:mid]
    highlight = word[mid]
    after = word[mid + 1:]

    text_display.insert("1.0", before)
    text_display.insert("end", highlight, "red")
    text_display.insert("end", after)
    text_display.tag_add("center", "1.0", "end")
    text_display.tag_configure("center", justify="center")


# --- KELİME GÖSTERİMİ ---
def show_next_word():
    global word_index, kelime_gosterimi_aktif
    if kelime_gosterimi_aktif and word_index < len(words) and word_index < maksimum_kelime_sayisi:
        show_word_highlighted(words[word_index].upper())
        word_index += 1
        root.after(hiz_ms, show_next_word)
    else:
        geri_don()


# --- DOSYA SEÇ ---
def select_file():
    global words, word_index, kelime_gosterimi_aktif
    filetypes = (('Text files', '*.txt'), ('All files', '*.*'))
    filename = fd.askopenfilename(title='Open a file', initialdir='.', filetypes=filetypes)

    if filename:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
            all_words = text.split()
            words.clear()
            words.extend(all_words[:maksimum_kelime_sayisi])
        word_index = 0
        kelime_gosterimi_aktif = True
        open_button.pack_forget()
        text_display.pack(expand=True, fill="both")
        show_next_word()


# --- HIZ AYARLAMA ---
def hiz_degistir(ms, label):
    global hiz_ms
    hiz_ms = ms
    secili_hiz_label.set(label)


# --- SPACE = DURDUR / DEVAM ---
def toggle_durum(event=None):
    global kelime_gosterimi_aktif
    if word_index >= maksimum_kelime_sayisi:
        return
    kelime_gosterimi_aktif = not kelime_gosterimi_aktif
    if kelime_gosterimi_aktif:
        show_next_word()


# --- ESC = ANA MENÜ ---
def geri_don(event=None):
    global kelime_gosterimi_aktif, word_index
    kelime_gosterimi_aktif = False
    word_index = 0
    text_display.delete("1.0", tk.END)
    text_display.pack_forget()
    open_button.pack(pady=20)


# --- GÖRÜNÜM ---
open_button = ttk.Button(root, text='Dosya Aç', command=select_file)
open_button.pack(pady=20)

# --- MENÜ ---
menubar = Menu(root)
hiz_menu = Menu(menubar, tearoff=0)
hiz_menu.add_radiobutton(label="✓ Yavaş (1sn)", command=lambda: hiz_degistir(1000, "✓ Yavaş (1sn)"), variable=secili_hiz_label, value="✓ Yavaş (1sn)")
hiz_menu.add_radiobutton(label="✓ Orta (0.5sn)", command=lambda: hiz_degistir(500, "✓ Orta (0.5sn)"), variable=secili_hiz_label, value="✓ Orta (0.5sn)")
hiz_menu.add_radiobutton(label="✓ Hızlı (0.25sn)", command=lambda: hiz_degistir(250, "✓ Hızlı (0.25sn)"), variable=secili_hiz_label, value="✓ Hızlı (0.25sn)")
menubar.add_cascade(label="Hız Ayarı", menu=hiz_menu)
root.config(menu=menubar)

# --- TUŞLAR ---
root.bind("<space>", toggle_durum)
root.bind("<Escape>", geri_don)

root.mainloop()
