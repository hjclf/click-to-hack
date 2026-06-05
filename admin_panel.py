import tkinter as tk
from tkinter import messagebox
import requests

class AdminPanel:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Admin Panel")
        self.root.geometry("500x300")

        self.link_label = tk.Label(self.root, text="लिंक जनरेट करें")
        self.link_label.pack()
        self.link_entry = tk.Entry(self.root)
        self.link_entry.pack()
        self.link_button = tk.Button(self.root, text="जनरेट", command=self.generate_link)
        self.link_button.pack()

        self.lock_label = tk.Label(self.root, text="डिवाइस लॉक करें")
        self.lock_label.pack()
        self.lock_entry = tk.Entry(self.root)
        self.lock_entry.pack()
        self.lock_button = tk.Button(self.root, text="लॉक", command=self.lock_device)
        self.lock_button.pack()

        self.unlock_label = tk.Label(self.root, text="डिवाइस अनलॉक करें")
        self.unlock_label.pack()
        self.unlock_entry = tk.Entry(self.root)
        self.unlock_entry.pack()
        self.unlock_button = tk.Button(self.root, text="अनलॉक", command=self.unlock_device)
        self.unlock_button.pack()

        self.status_label = tk.Label(self.root, text="डिवाइस स्टेटस चेक करें")
        self.status_label.pack()
        self.status_entry = tk.Entry(self.root)
        self.status_entry.pack()
        self.status_button = tk.Button(self.root, text="चेक", command=self.check_status)
        self.status_button.pack()

    def generate_link(self):
        link = "https://example.com/link"
        self.link_entry.delete(0, tk.END)
        self.link_entry.insert(0, link)

    def lock_device(self):
        device_id = self.lock_entry.get()
        url = f"https://example.com/lock/{device_id}"
        try:
            response = requests.post(url)
            if response.status_code == 200:
                messagebox.showinfo("सफल", "डिवाइस लॉक हो गया है")
            else:
                messagebox.showerror("असफल", "डिवाइस लॉक नहीं हो पाया")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("एरर", f"कनेक्शन एरर: {e}")

    def unlock_device(self):
        device_id = self.unlock_entry.get()
        url = f"https://example.com/unlock/{device_id}"
        try:
            response = requests.post(url)
            if response.status_code == 200:
                messagebox.showinfo("सफल", "डिवाइस अनलॉक हो गया है")
            else:
                messagebox.showerror("असफल", "डिवाइस अनलॉक नहीं हो पाया")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("एरर", f"कनेक्शन एरर: {e}")

    def check_status(self):
        device_id = self.status_entry.get()
        url = f"https://example.com/status/{device_id}"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                status = response.json().get("status", "अज्ञात")
                messagebox.showinfo("डिवाइस स्टेटस", status)
            else:
                messagebox.showerror("असफल", "डिवाइस स्टेटस नहीं मिल पाया")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("एरर", f"कनेक्शन एरर: {e}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    admin_panel = AdminPanel()
    admin_panel.run()
