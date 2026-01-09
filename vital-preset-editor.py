import sys
import json
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def main():
    if len(sys.argv) < 2:
        messagebox.showerror("Error", "No JSON file provided.")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        with open(filename, 'r') as f:
            data = json.load(f)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load JSON: {e}")
        sys.exit(1)

    # Configure these variables based on your needs
    key_to_modify = "preset_style"  # Replace with the actual key in your JSON
    options = ["Bass", "Lead", "Keys", "Pad", "Percussion", "Sequence", "Experiment", "Sfx", "Template"]  # Replace with the dropdown options

    if key_to_modify not in data:
        messagebox.showerror("Error", f"Key '{key_to_modify}' not found in JSON.")
        sys.exit(1)

    current_value = data[key_to_modify]

    root = tk.Tk()
    
    # NEW: Center the window on the screen
    root.update_idletasks()  # Ensure window size is calculated
    width = 300              # Desired window width (adjust if you want it wider)
    height = 150             # Desired window height
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    root.resizable(False, False)  # Optional: prevent resizing
    
    root.title("Vital preset style editor v0.1")

    label = tk.Label(root, text=f"Modify '{key_to_modify}':")
    label.pack(pady=10)

    combo = ttk.Combobox(root, values=options)
    combo.set(current_value if current_value in options else options[0])
    combo.pack(pady=10)
    # NEW: Focus the dropdown and select its content when the window opens
    combo.focus_set()          # Gives keyboard focus

    def save_and_close():
        new_value = combo.get()
        data[key_to_modify] = new_value
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
            root.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save JSON: {e}")

    save_button = tk.Button(root, text="Save", command=save_and_close)
    save_button.pack(pady=10)
    
    # KEY FIX: Bind Enter key to trigger Save from anywhere in the window
    root.bind('<Return>', lambda event: save_and_close())

    root.mainloop()

if __name__ == "__main__":
    main()