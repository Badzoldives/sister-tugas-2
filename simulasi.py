import tkinter as tk
from tkinter import ttk, scrolledtext


class SimulasiModel:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1300x700")

        # Warna
        self.WARNA_ORANG = "#3498db"
        self.WARNA_OBJEK = "#95a5a6"
        self.WARNA_AKTIF = "#2ecc71"
        self.WARNA_PESAN = "#e74c3c"
        self.WARNA_LATAR = "#ecf0f1"

        self.rr_sedang_berjalan = False
        self.ps_sedang_berjalan = False

        self._atur_tampilan()

    def _atur_tampilan(self):
        frame_utama = ttk.Frame(self.root, padding="10")
        frame_utama.pack(fill=tk.BOTH, expand=True)
        frame_utama.columnconfigure(0, weight=1)
        frame_utama.columnconfigure(1, weight=1)
        frame_utama.rowconfigure(0, weight=1)

        frame_rr = ttk.LabelFrame(
            frame_utama,
            text="Model: Request-Response (Memesan Kopi)",
            padding="10",
        )
        frame_rr.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self._atur_ui_req_res(frame_rr)

        frame_ps = ttk.LabelFrame(
            frame_utama,
            text="Model: Publish-Subscribe (Papan Pengumuman)",
            padding="10",
        )
        frame_ps.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self._atur_ui_pub_sub(frame_ps)

    def _gambar_ikon_orang(self, kanvas, x, y, tag, tag_bagian_aktif="kepala"):
        """Gambar ikon orang (stick figure)."""
        kanvas.create_oval(
            x - 10,
            y - 25,
            x + 10,
            y - 5,
            fill=self.WARNA_ORANG,
            tags=(tag, f"{tag}_{tag_bagian_aktif}"),
        )
        kanvas.create_line(x, y - 5, x, y + 15, width=3, fill=self.WARNA_ORANG, tags=tag)
        kanvas.create_line(x - 15, y + 5, x + 15, y + 5, width=3, fill=self.WARNA_ORANG, tags=tag)
        kanvas.create_line(x, y + 15, x - 10, y + 30, width=3, fill=self.WARNA_ORANG, tags=tag)
        kanvas.create_line(x, y + 15, x + 10, y + 30, width=3, fill=self.WARNA_ORANG, tags=tag)

    def _gambar_ikon_barista(self, kanvas, x, y, tag):
        self._gambar_ikon_orang(kanvas, x, y, tag)
        kanvas.create_rectangle(x - 50, y + 10, x + 50, y + 80, fill=self.WARNA_OBJEK, outline="")
        kanvas.create_text(x, y + 50, text="BARISTA", font=("Arial", 9, "bold"))

    def _gambar_ikon_pelanggan(self, kanvas, x, y, tag):
        self._gambar_ikon_orang(kanvas, x, y, tag)
        kanvas.create_text(x, y + 50, text="PELANGGAN", font=("Arial", 9, "bold"))

    def _gambar_ikon_papan_pengumuman(self, kanvas, x, y, tag):
        kanvas.create_rectangle(
            x - 60,
            y - 40,
            x + 60,
            y + 40,
            fill="#8c5a3b",
            tags=(tag, f"{tag}_papan"),
        )
        kanvas.create_rectangle(x - 5, y + 40, x + 5, y + 60, fill="#654321", tags=tag)
        kanvas.create_text(x, y + 75, text="PAPAN PENGUMUMAN", font=("Arial", 9, "bold"))

    def _atur_ui_req_res(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(0, weight=1)

        self.kanvas_rr = tk.Canvas(parent, bg=self.WARNA_LATAR)
        self.kanvas_rr.grid(row=0, column=0, sticky="nsew")

        self._gambar_ikon_pelanggan(self.kanvas_rr, 150, 150, "PELANGGAN")
        self._gambar_ikon_barista(self.kanvas_rr, 450, 150, "BARISTA")

        self.tombol_rr = ttk.Button(parent, text="Mulai Pesan Kopi", command=self.jalankan_simulasi_rr)
        self.tombol_rr.grid(row=1, column=0, pady=10)
        self.log_rr = scrolledtext.ScrolledText(parent, height=5, wrap=tk.WORD)
        self.log_rr.grid(row=2, column=0, sticky="nsew", pady=5)

    def _atur_ui_pub_sub(self, parent):
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(0, weight=1)

        self.kanvas_ps = tk.Canvas(parent, bg=self.WARNA_LATAR)
        self.kanvas_ps.grid(row=0, column=0, sticky="nsew")

        self._gambar_ikon_orang(self.kanvas_ps, 100, 180, "Guru")
        self.kanvas_ps.create_text(100, 225, text="Guru", font=("Arial", 9, "bold"))

        self._gambar_ikon_papan_pengumuman(self.kanvas_ps, 325, 180, "PAPAN")

        self._gambar_ikon_orang(self.kanvas_ps, 550, 80, "PEMBACA_1")
        self.kanvas_ps.create_text(550, 125, text="PEMBACA 1", font=("Arial", 9, "bold"))
        self._gambar_ikon_orang(self.kanvas_ps, 550, 180, "PEMBACA_2")
        self.kanvas_ps.create_text(550, 225, text="PEMBACA 2", font=("Arial", 9, "bold"))
        self._gambar_ikon_orang(self.kanvas_ps, 550, 280, "PEMBACA_3")
        self.kanvas_ps.create_text(550, 325, text="PEMBACA 3", font=("Arial", 9, "bold"))

        self.tombol_ps = ttk.Button(parent, text="Tempel Pengumuman", command=self.jalankan_simulasi_ps)
        self.tombol_ps.grid(row=1, column=0, pady=10)
        self.log_ps = scrolledtext.ScrolledText(parent, height=5, wrap=tk.WORD)
        self.log_ps.grid(row=2, column=0, sticky="nsew", pady=5)

    def _catat_log(self, widget_log, pesan):
        widget_log.insert(tk.END, f"- {pesan}\n")
        widget_log.see(tk.END)
        self.root.update_idletasks()

    def _sorot_komponen(self, kanvas, tag, aktif=True, bagian="kepala"):
        warna = self.WARNA_AKTIF if aktif else self.WARNA_ORANG
        kanvas.itemconfig(f"{tag}_{bagian}", fill=warna)

    def _animasi_pesan(self, kanvas, posisi_awal, posisi_akhir, setelah_selesai=None, benda="cangkir"):
        x1, y1 = posisi_awal
        x2, y2 = posisi_akhir

        gagang = None
        if benda == "cangkir":
            objek = kanvas.create_rectangle(x1 - 8, y1 - 10, x1 + 8, y1 + 5, fill=self.WARNA_PESAN, outline="")
            gagang = kanvas.create_rectangle(x1 + 8, y1 - 7, x1 + 12, y1, fill=self.WARNA_PESAN, outline="")
        else:
            objek = kanvas.create_rectangle(x1 - 10, y1 - 7, x1 + 10, y1 + 7, fill="white", outline="black")

        jumlah_langkah = 60
        dx = (x2 - x1) / jumlah_langkah
        dy = (y2 - y1) / jumlah_langkah

        def langkah_gerak(langkah):
            if langkah < jumlah_langkah:
                kanvas.move(objek, dx, dy)
                if gagang is not None:
                    kanvas.move(gagang, dx, dy)
                self.root.after(15, langkah_gerak, langkah + 1)
            else:
                kanvas.delete(objek)
                if gagang is not None:
                    kanvas.delete(gagang)
                if setelah_selesai:
                    setelah_selesai()

        langkah_gerak(0)

    def jalankan_simulasi_rr(self):
        if self.rr_sedang_berjalan:
            return
        self.rr_sedang_berjalan = True

        self.tombol_rr.config(state=tk.DISABLED)
        self.log_rr.delete("1.0", tk.END)

        self._catat_log(self.log_rr, "Pelanggan membuat pesanan (request)...")
        self._sorot_komponen(self.kanvas_rr, "PELANGGAN", True)
        self._animasi_pesan(
            self.kanvas_rr,
            (150, 150),
            (450, 150),
            benda="cangkir",
            setelah_selesai=self.rr_langkah2_barista_menerima,
        )

    def rr_langkah2_barista_menerima(self):
        self._sorot_komponen(self.kanvas_rr, "PELANGGAN", False)
        self._sorot_komponen(self.kanvas_rr, "BARISTA", True)
        self._catat_log(self.log_rr, "Barista menerima & membuat kopi (proses)...")
        self.root.after(1500, self.rr_langkah3_barista_memberi)

    def rr_langkah3_barista_memberi(self):
        self._catat_log(self.log_rr, "Barista memberikan kopi (response)...")
        self._animasi_pesan(
            self.kanvas_rr,
            (450, 150),
            (150, 150),
            benda="cangkir",
            setelah_selesai=self.rr_langkah4_pelanggan_menerima,
        )

    def rr_langkah4_pelanggan_menerima(self):
        self._sorot_komponen(self.kanvas_rr, "BARISTA", False)
        self._sorot_komponen(self.kanvas_rr, "PELANGGAN", True)
        self._catat_log(self.log_rr, "Pelanggan menerima kopi. Transaksi selesai.")

        def selesai():
            self._sorot_komponen(self.kanvas_rr, "PELANGGAN", False)
            self.tombol_rr.config(state=tk.NORMAL)
            self.rr_sedang_berjalan = False

        self.root.after(1000, selesai)

    def jalankan_simulasi_ps(self):
        if self.ps_sedang_berjalan:
            return
        self.ps_sedang_berjalan = True

        self.tombol_ps.config(state=tk.DISABLED)
        self.log_ps.delete("1.0", tk.END)

        self._catat_log(self.log_ps, "Guru menempelkan pengumuman...")
        self._sorot_komponen(self.kanvas_ps, "Guru", True)
        self._animasi_pesan(
            self.kanvas_ps,
            (100, 180),
            (325, 180),
            benda="kertas",
            setelah_selesai=self.ps_langkah2_papan_aktif,
        )

    def ps_langkah2_papan_aktif(self):
        self._sorot_komponen(self.kanvas_ps, "Guru", False)
        self.kanvas_ps.itemconfig("PAPAN_papan", fill=self.WARNA_AKTIF)
        self._catat_log(self.log_ps, "Pengumuman tertempel di papan...")
        self._catat_log(self.log_ps, "Orang-orang yang tertarik mulai membaca...")

        self.ps_langkah3_pembaca_membaca("PEMBACA_1")
        self.ps_langkah3_pembaca_membaca("PEMBACA_2")
        self.ps_langkah3_pembaca_membaca("PEMBACA_3")

        def selesai():
            self.kanvas_ps.itemconfig("PAPAN_papan", fill="#8c5a3b")
            self._catat_log(self.log_ps, "Siklus selesai.")
            self.tombol_ps.config(state=tk.NORMAL)
            self.ps_sedang_berjalan = False

        self.root.after(1500, selesai)

    def ps_langkah3_pembaca_membaca(self, tag_pembaca):
        self._sorot_komponen(self.kanvas_ps, tag_pembaca, True)
        self._catat_log(self.log_ps, f"{tag_pembaca.replace('_', ' ')} membaca pengumuman.")
        self.root.after(1000, lambda: self._sorot_komponen(self.kanvas_ps, tag_pembaca, False))


if __name__ == "__main__":
    root = tk.Tk()
    app = SimulasiModel(root)
    root.mainloop()
