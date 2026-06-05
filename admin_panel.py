import os
import sys
import tkinter as tk
from tkinter import messagebox
import requests
import json

class AdminPanel:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Admin Panel")
        self.root.geometry("500x300")

        # लिंक जनरेट करने का ऑप्शन
        self.link_label = tk.Label(self.root, text="लिंक जनरेट करें")
        self.link_label.pack()
        self.link_entry = tk.Entry(self.root)
        self.link_entry.pack()
        self.link_button = tk.Button(self.root, text="जनरेट", command=self.generate_link)
        self.link_button.pack()

        # डिवाइस लॉक करने का ऑप्शन
        self.lock_label = tk.Label(self.root, text="डिवाइस लॉक करें")
        self.lock_label.pack()
        self.lock_button = tk.Button(self.root, text="लॉक", command=self.lock_device)
        self.lock_button.pack()

        # डिवाइस अनलॉक करने का ऑप्शन
        self.unlock_label = tk.Label(self.root, text="डिवाइस अनलॉक करें")
        self.unlock_label.pack()
        self.unlock_button = tk.Button(self.root, text="अनलॉक", command=self.unlock_device)
        self.unlock_button.pack()

        # डिवाइस स्टेटस चेक करने का ऑप्शन
        self.status_label = tk.Label(self.root, text="डिवाइस स्टेटस चेक करें")
        self.status_label.pack()
        self.status_button = tk.Button(self.root, text="चेक", command=self.check_status)
        self.status_button.pack()

    def generate_link(self):
        # लिंक जनरेट करने का कोड
        link = "https://example.com/link"
        self.link_entry.delete(0, tk.END)
        self.link_entry.insert(0, link)

    def lock_device(self):
        # डिवाइस लॉक करने का कोड
        device_id = self.link_entry.get()
        url = f"https://example.com/lock/{device_id}"
        response = requests.post(url)
        if response.status_code == 200:
            messagebox.showinfo("डिवाइस लॉक हो गया", "डिवाइस लॉक हो गया है")
        else:
            messagebox.showerror("डिवाइस लॉक नहीं हो पाया", "डिवाइस लॉक नहीं हो पाया है")

    def unlock_device(self):
        # डिवाइस अनलॉक करने का कोड
        device_id = self.link_entry.get()
        url = f"https://example.com/unlock/{device_id}"
        response = requests.post(url)
        if response.status_code == 200:
            messagebox.showinfo("डिवाइस अनलॉक हो गया", "डिवाइस अनलॉक हो गया है")
        else:
            messagebox.showerror("डिवाइस अनलॉक नहीं हो पाया", "डिवाइस अनलॉक नहीं हो पाया है")

    def check_status(self):
        # डिवाइस स्टेटस चेक करने का कोड
        device_id = self.link_entry.get()
        url = f"https://example.com/status/{device_id}"
        response = requests.get(url)
        if response.status_code == 200:
            status = response.json()["status"]
            messagebox.showinfo("डिवाइस स्टेटस", status)
        else:
            messagebox.showerror("डिवाइस स्टेटस नहीं मिल पाया", "डिवाइस स्टेटस नहीं मिल पाया है")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    admin_panel = AdminPanel()
    admin_panel.run()
