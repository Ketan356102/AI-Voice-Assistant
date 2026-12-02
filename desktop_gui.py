
import customtkinter as ctk

# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class VoiceAssistantGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("AI Voice Assistant")
        self.geometry("950x650")
        self.minsize(750, 500)

        # Main heading
        self.heading = ctk.CTkLabel(
            self,
            text="AI Voice Assistant",
            font=("Arial", 28, "bold")
        )
        self.heading.pack(pady=(25, 5))

        self.subtitle = ctk.CTkLabel(
            self,
            text="Your personal intelligent assistant",
            font=("Arial", 14)
        )
        self.subtitle.pack(pady=5)

        # Status
        self.status = ctk.CTkLabel(
            self,
            text="● GUI Ready",
            text_color="#22c55e",
            font=("Arial", 15, "bold")
        )
        self.status.pack(pady=20)

        # Conversation area
        self.chat_box = ctk.CTkTextbox(
            self,
            width=800,
            height=350,
            font=("Arial", 15),
            corner_radius=12
        )
        self.chat_box.pack(padx=30, pady=10, fill="both", expand=True)

        self.chat_box.insert(
            "end",
            "Assistant: Hello! Welcome to your AI Voice Assistant.\n\n"
            "Your desktop interface is ready.\n"
        )
        self.chat_box.configure(state="disabled")

        # Footer
        self.footer = ctk.CTkLabel(
            self,
            text="Powered by Python • Groq • Deepgram",
            font=("Arial", 12)
        )
        self.footer.pack(pady=15)


if __name__ == "__main__":
    app = VoiceAssistantGUI()
    app.mainloop()
