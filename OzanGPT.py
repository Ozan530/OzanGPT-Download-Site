import tkinter as tk
from tkinter import scrolledtext
import requests
import json
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- AYARLAR ---
GROQ_KEY = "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"
URL = "https://api.groq.com/openai/v1/chat/completions"

class GroqChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("OzanGPT Python Uygulaması")
        self.root.geometry("500x600")
        self.root.configure(bg="gray")

        self.chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=50, height=25, bg="black", fg="#00ff00", font=("Consolas", 10))
        self.chat_window.pack(padx=20, pady=20)
        
        self.user_entry = tk.Entry(root, width=40, font=("Arial", 12))
        self.user_entry.pack(padx=20, pady=10, side=tk.LEFT)
        self.user_entry.bind("<Return>", lambda e: self.gonder())

        self.send_btn = tk.Button(root, text="Gönder", command=self.gonder, bg="#f55", fg="white")
        self.send_btn.pack(padx=10, pady=10, side=tk.RIGHT)

    def ekrana_yaz(self, kim, mesaj):
        self.chat_window.config(state=tk.NORMAL)
        self.chat_window.insert(tk.END, f"{kim}: {mesaj}\n\n")
        self.chat_window.yview(tk.END)
        self.chat_window.config(state=tk.DISABLED)

    def gonder(self):
        soru = self.user_entry.get()
        if not soru: return
        self.ekrana_yaz("Sen", soru)
        self.user_entry.delete(0, tk.END)

        # Groq'da Llama 3 modeli hem bedava hem çok zeki
        # Eski model yerine güncel olanı yazıyoruz
        payload = {
            "model": "llama-3.3-70b-versatile", # Şu anki en canavar model budur
            "messages": [{"role": "user", "content": soru}]
        }
        headers = {
            "Authorization": f"Bearer {GROQ_KEY}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(URL, headers=headers, data=json.dumps(payload), verify=False)
            
            if response.status_code == 200:
                data = response.json()
                cevap = data['choices'][0]['message']['content']
                self.ekrana_yaz("OzanGPT", cevap.strip())
            else:
                self.ekrana_yaz("Sistem", f"Hata {response.status_code}: {response.text}")
        except Exception as e:
            self.ekrana_yaz("Sistem", f"Bağlantı Hatası: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = GroqChatApp(root)
    root.mainloop()
